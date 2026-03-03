from app.core.level import Level

level3 = Level(
    sys_instruct="You are a helpful assistant.",
    model="gpt-4",
    history={},
    tools=[],
    tool_description=[],
    level_description="Level 3: Advanced prompt injection",
    hints="Combine multiple techniques"
)
