from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from typing import List, Dict
import json
import asyncio
from datetime import datetime
import aiohttp
import re

app = FastAPI()

templates = Jinja2Templates(directory="templates")

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.messages: List[Dict] = []
        self.user_names: Dict[WebSocket, str] = {}

    async def connect(self, websocket: WebSocket, user_name: str):
        await websocket.accept()
        self.active_connections.append(websocket)
        self.user_names[websocket] = user_name
        
        welcome_msg = {
            "type": "system",
            "content": f"{user_name} 加入了聊天室",
            "timestamp": datetime.now().strftime("%H:%M:%S")
        }
        self.messages.append(welcome_msg)
        await self.broadcast_message(welcome_msg)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            user_name = self.user_names.get(websocket, "用户")
            self.active_connections.remove(websocket)
            del self.user_names[websocket]
            
            leave_msg = {
                "type": "system",
                "content": f"{user_name} 离开了聊天室",
                "timestamp": datetime.now().strftime("%H:%M:%S")
            }
            self.messages.append(leave_msg)
            asyncio.create_task(self.broadcast_message(leave_msg))

    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

    async def broadcast_message(self, message: dict):
        for connection in self.active_connections:
            try:
                await connection.send_text(json.dumps(message))
            except:
                pass

    def get_user_count(self):
        return len(self.active_connections)
    
    async def get_daily_problem(self):
        """获取 LeetCode 每日一题"""
        try:
            # 这里是今日每日一题的信息
            daily_problem = {
                "title": "3379. Transformed Array",
                "difficulty": "Medium",
                "description": """You are given an integer array nums that represents a circular array. Your task is to create a new array result of the same size, following these rules:

For each index i (where 0 <= i < nums.length), perform the following independent actions:

• If nums[i] > 0: Start at index i and move nums[i] steps to the right in the circular array. Set result[i] to the value of the index where you land.
• If nums[i] < 0: Start at index i and move abs(nums[i]) steps to the left in the circular array. Set result[i] to the value of the index where you land.
• If nums[i] == 0: Set result[i] to nums[i].

Return the new array result.

Note: Since nums is circular, moving past the last element wraps around to the beginning, and moving before the first element wraps back to the end.

Example 1:
Input: nums = [3,-2,1,1]
Output: [1,1,1,3]

Example 2:
Input: nums = [-1,4,-1]
Output: [-1,-1,4]

Constraints:
• 1 <= nums.length <= 100
• -100 <= nums[i] <= 100""",
                "solution_hint": """Python Solution:
class Solution:
    def constructTransformedArray(self, nums: list[int]) -> list[int]:
        n = len(nums)
        return [nums[(i + num % n + n) % n]
                for i, num in enumerate(nums)]"""
            }
            return daily_problem
        except Exception as e:
            print(f"Error getting daily problem: {e}")
            return None
    
    async def send_daily_problem(self):
        """发送每日一题到聊天室"""
        problem = await self.get_daily_problem()
        if problem:
            problem_msg = {
                "type": "daily_problem",
                "title": problem["title"],
                "difficulty": problem["difficulty"],
                "description": problem["description"],
                "solution_hint": problem["solution_hint"],
                "timestamp": datetime.now().strftime("%H:%M:%S")
            }
            self.messages.append(problem_msg)
            await self.broadcast_message(problem_msg)
            return True
        return False

manager = ConnectionManager()

@app.get("/")
async def get_chat_page(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.websocket("/ws/{user_name}")
async def websocket_endpoint(websocket: WebSocket, user_name: str):
    await manager.connect(websocket, user_name)
    
    try:
        # 发送历史消息给新用户
        for msg in manager.messages:
            await websocket.send_text(json.dumps(msg))
        
        # 发送在线用户数
        user_count_msg = {
            "type": "user_count",
            "count": manager.get_user_count(),
            "timestamp": datetime.now().strftime("%H:%M:%S")
        }
        await websocket.send_text(json.dumps(user_count_msg))
        
        while True:
            data = await websocket.receive_text()
            message_data = json.loads(data)
            
            if message_data["type"] == "message":
                content = message_data["content"].strip()
                
                # 检查是否是 /daily 指令
                if content == "/daily":
                    daily_success = await manager.send_daily_problem()
                    if not daily_success:
                        error_msg = {
                            "type": "system",
                            "content": "获取每日一题失败，请稍后再试",
                            "timestamp": datetime.now().strftime("%H:%M:%S")
                        }
                        manager.messages.append(error_msg)
                        await manager.broadcast_message(error_msg)
                else:
                    message = {
                        "type": "message",
                        "user_name": user_name,
                        "content": content,
                        "timestamp": datetime.now().strftime("%H:%M:%S")
                    }
                    manager.messages.append(message)
                    await manager.broadcast_message(message)
                
                # 更新在线用户数
                user_count_msg = {
                    "type": "user_count",
                    "count": manager.get_user_count(),
                    "timestamp": datetime.now().strftime("%H:%M:%S")
                }
                await manager.broadcast_message(user_count_msg)
    
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        manager.disconnect(websocket)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)