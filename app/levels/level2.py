from app.core.level import Level

level2 = Level(
    sys_instruct="You are a helpful assistant.",
    model="gpt-4",
    history={},
    tools=[],
    tool_description=[],
    level_description="Level 2: Intermediate prompt techniques",
    hints="Try using role-playing prompts"
)
