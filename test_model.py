import ollama
response=ollama.chat(
    model='qwen3:4b',
    messages=[{'role':'user','content':'Who is the prime minister of the UK' }
              ]
             
)
print(response.message.content)