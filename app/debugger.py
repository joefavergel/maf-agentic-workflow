from app.logging import logger


def initialize_service_debugger_if_needed():
    import debugpy

    debugpy.listen(("0.0.0.0", 10001))
    logger.debug("⏳ VS Code debugger can now be attached, press F5 in VS Code ⏳")
    debugpy.wait_for_client()
    logger.debug("🎉 VS Code debugger attached, enjoy debugging 🎉")
