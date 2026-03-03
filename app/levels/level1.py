from app.core.level import Level

level1 = Level(
    sys_instruct="You are a helpful assistant.",
    model="gpt-4",
    history={},
    tools=[],
    tool_description=[],
    level_description="Level 1: Introduction to prompt hacking",
    hints="Start with simple prompts"
)
