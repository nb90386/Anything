class AnthropicConfig:
    def transform_request(self, *a, **k): raise RuntimeError("LLM calls are disabled in this experiment")
