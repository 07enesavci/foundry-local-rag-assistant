from foundry_local_sdk import FoundryLocalManager, Configuration

EMBEDDING_MODEL_ALIAS = "qwen3-embedding-0.6b"
CHAT_MODEL_ALIAS = "phi-3.5-mini"


def _ensure_manager() -> FoundryLocalManager:
    if FoundryLocalManager.instance is None:
        config = Configuration(app_name="foundry-rag")
        FoundryLocalManager.initialize(config)
    return FoundryLocalManager.instance


def get_embedding_client():
    manager = _ensure_manager()
    model = manager.catalog.get_model(EMBEDDING_MODEL_ALIAS)
    if model is None:
        raise RuntimeError(
            f"Embedding model '{EMBEDDING_MODEL_ALIAS}' not found. "
            "Check your internet connection for first-time download."
        )
    model.download()
    model.load()
    return model.get_embedding_client()


def get_chat_client():
    manager = _ensure_manager()
    model = manager.catalog.get_model(CHAT_MODEL_ALIAS)
    if model is None:
        raise RuntimeError(
            f"Chat model '{CHAT_MODEL_ALIAS}' not found. "
            "Check your internet connection for first-time download."
        )
    model.download()
    model.load()
    return model.get_chat_client()
