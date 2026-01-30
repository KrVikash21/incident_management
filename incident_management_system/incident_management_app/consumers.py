import json
from channels.generic.websocket import AsyncWebsocketConsumer
import logging
logger = logging.getLogger(__name__)

class PrintProgressConsumer(AsyncWebsocketConsumer):
    """
    WebSocket consumer to send print progress updates to clients.
    
    This consumer listens for progress updates related to incident report printing tasks
    and sends them to connected WebSocket clients in real-time."""
    async def connect(self):
        self.task_id = self.scope["url_route"]["kwargs"]["task_id"]
        self.group_name = f"print_{self.task_id}"
        logger.info(f"Socket connecting at : {self.group_name}")
        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name
        )
        await self.accept()
        print("🔥 WEBSOCKET CONNECTED 🔥")
        await self.send("Connected")

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name
        )

    async def progress_update(self, event):
        logger.info(f"Data sent to : {self.group_name}")
        await self.send(text_data=json.dumps(event["data"]))
