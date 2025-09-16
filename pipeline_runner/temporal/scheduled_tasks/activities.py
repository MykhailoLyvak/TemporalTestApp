import datetime
from temporalio import activity

@activity.defn
async def heartbeat(name: str) -> str:
    message = f"Heartbeat from {name} at {datetime.datetime.now()}"
    activity.logger.info(message)
    return message
