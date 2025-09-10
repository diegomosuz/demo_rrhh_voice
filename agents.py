from litellm import completion

SYSTEM = """Sos un asistente para consultas de RRHH/e-commerce.
Siempre responde con base en las políticas proporcionadas (contexto). 
Incluí citas entre corchetes cuando uses una política.
"""

def llm_answer(query, context, model="gpt-4o-mini"):
    messages = [
        {"role":"system","content":SYSTEM},
        {"role":"user","content":f"Pregunta: {query}\n\nContexto:\n{context}"}
    ]
    resp = completion(model=model, messages=messages)
    return resp.choices[0].message["content"]

def compliance_check(answer:str)->str:
    if "tarjeta" in answer.lower():
        return answer + "\n\n⚠️ Compliance: No solicitar datos de tarjeta."
    if "costo" in answer.lower() and "sin costo" not in answer.lower():
        return answer + "\n\n⚠️ Recordar aclarar condiciones de costo."
    return answer
