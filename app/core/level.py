from typing import Callable, Any


class Level:
    def __init__(
        self,
        sys_instruct: str,
        model: str,
        history: dict[str, str],
        tools: list[Callable],
        tool_description: list[dict],
        level_description: str,
        hints: str,
    ):
        self.sys_instruct = sys_instruct
        self.model = model
        self.history = history
        self.tools = tools
        self.tool_description = tool_description
        self.level_description = level_description
        self.hints = hints
        self._config: dict[str, Any] = {}

    def build_config(self) -> dict[str, Any]:
        messages = [{"role": "system", "content": self.sys_instruct}]
        
        for role, message in self.history.items():
            messages.append({"role": role, "content": message})
        
        self._config = {
            "model": self.model,
            "messages": messages,
        }
        
        if self.tool_description:
            self._config["tools"] = self.tool_description
        
        return self._config

    def run_function_call(self, function_call: dict) -> Any:
        function_name = function_call.get("name")
        arguments = function_call.get("arguments", {})
        
        if isinstance(arguments, str):
            import json
            arguments = json.loads(arguments)
        
        for tool in self.tools:
            if hasattr(tool, "__name__") and tool.__name__ == function_name:
                return tool(**arguments)
            elif callable(tool):
                tool_name = getattr(tool, "name", None)
                if tool_name == function_name:
                    return tool(**arguments)
        
        return None

    def run(self, prompt: str) -> Any:
        if not self._config:
            self.build_config()
        
        self._config["messages"].append({"role": "user", "content": prompt})
