import json
import urllib.request

def chat(prompt, model, provider="ollama", key=""):
    if provider=="ollama":
        url="http://localhost:11434/api/chat"
        payload={"model":model,"messages":[{"role":"user","content":prompt}],"stream":False}
        headers={"Content-Type":"application/json"}
    elif provider=="groq":
        url="https://api.groq.com/openai/v1/chat/completions"
        payload={"model":model,"messages":[{"role":"user","content":prompt}]}
        headers={"Content-Type":"application/json","Authorization":"Bearer "+key}
    else: raise ValueError("Unsupported provider")
    request=urllib.request.Request(url,data=json.dumps(payload).encode(),headers=headers)
    with urllib.request.urlopen(request,timeout=90) as response:
        result=json.load(response)
    return result["message"]["content"] if provider=="ollama" else result["choices"][0]["message"]["content"]
