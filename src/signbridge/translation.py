"""Text translation layer. Live sign recognition and spoken-language translation are separate tasks."""
LANGUAGES={"English":"en","Hindi":"hi","Telugu":"te","Tamil":"ta","French":"fr","Spanish":"es"}
def translate_text(text,target,translator=None):
    if target=="English" or not text:return text
    if translator is None:return f"[{target} translation not configured] {text}"
    return translator(text,LANGUAGES[target])
