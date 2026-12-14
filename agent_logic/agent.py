from typing import Any
from anthropic import Anthropic
from anthropic.types import Message
from exceptions.tokens_exhausted import TokensExhaustedException
import os

from agent_logic import tools


class Agent:

    client = Anthropic(api_key=os.environ['ANTHROPIC_API_KEY'])
    n_steps = 10

    def __init__(self):
        self.messages: list[dict[str, Any]] = []

    def use_tool(self, tool_name: str):
        pass

    def execute(self, user_query: str):
        self.messages.append({"role": "user", "query": user_query})

        for _ in range(Agent.n_steps):
            response: Message = Agent.client.messages.create(
                messages=self.messages,
                tools=tools,
                system="Think step by step before any action",
                model="claude-sonnet-5-5"
            )

            self.messages.append({"role": "assistant", "query": response.content})

            if response.stop_reason == "end_turn":
                return "".join(block.text for block in response.content if block.type == "text")

            if response.stop_reason == "max_tokens": raise TokensExhaustedException()

            tool_results = []

            for block in response.content:
                if block.type == "tool_use":
                    self.use_tool(block.name)