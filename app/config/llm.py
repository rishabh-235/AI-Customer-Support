# Why separate it?
# Imagine that later we want to change the model or add another configuration.
# We only need to modify this module rather than changing every agent, route and workflow.
# This is an example of separation of concerns.

from langchain_openrouter import ChatOpenRouter
from app.config.settings import settings

fallback_models = [
    model.strip()
    for model in settings.openrouter_fallback_models.split(",")
    if model.strip() and model.strip() != settings.openrouter_model
]

llm = ChatOpenRouter(
    model = settings.openrouter_model,
    api_key = settings.openrouter_api_key.get_secret_value(),
    temperature = 0,
    model_kwargs = {"models": fallback_models} if fallback_models else {},
    max_retries = 2
)