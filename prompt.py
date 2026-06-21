import os 
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

def get_deepseek_response(system_prompt, user_query):
    try:
        response = client.chat.completions.create(
            model="deepseek-chat",  
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_query}
            ],
            temperature=0.0  
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Erreur lors de l'appel à l'API : {str(e)}"
    
    
def build_prompt(query, retrieved_chunks):
    context_text=""
    for chunk in retrieved_chunks:
        context_text += f"[Source{chunk['id']}]:{chunk['text']}\n\n"
    system_instruction = (
        "Tu es un assistant documentaire financier et réglementaire ultra-fiable.\n"
        "Tu dois répondre à la question de l'utilisateur en te basant UNIQUEMENT sur le contexte fourni ci-dessous.\n\n"
        f"CONTEXTE DE RÉFÉRENCE :\n{context_text}\n"
        "CONSIGNES STRICTES :\n"
        "1. Si le contexte ne contient pas la réponse ou pas assez d'éléments, dis explicitement : 'Je ne trouve pas cette information dans les documents fournis.'\n"
        "2. Ne devine rien, n'invente rien, ignore tes connaissances générales.\n"
        "3. Cite obligatoirement les identifiants des sources utilisées (ex: [Source X]) dans ta réponse.\n"
        "4. Réponds dans la langue de la question si possible."
    )
    return system_instruction