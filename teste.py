"""
Script simples para testar o assistente sem interação do usuário
"""

import json
import unicodedata
from difflib import SequenceMatcher

class PythonHelper:
    def __init__(self, arquivo_conhecimento='data/base_conhecimento.json'):
        with open(arquivo_conhecimento, 'r', encoding='utf-8') as f:
            self.dados = json.load(f)
        self.topicos = self.dados['topicos']
    
    def normalizar_texto(self, texto):
        texto = texto.lower()
        texto = unicodedata.normalize('NFD', texto)
        texto = ''.join(char for char in texto if unicodedata.category(char) != 'Mn')
        return texto
    
    def calcular_similaridade(self, texto1, texto2):
        return SequenceMatcher(None, texto1, texto2).ratio()
    
    def buscar_resposta(self, pergunta):
        pergunta_normalizada = self.normalizar_texto(pergunta)
        
        melhor_match = None
        maior_score = 0
        
        for topico in self.topicos:
            pergunta_base = self.normalizar_texto(topico['pergunta'])
            score = self.calcular_similaridade(pergunta_normalizada, pergunta_base)
            
            if score > maior_score:
                maior_score = score
                melhor_match = topico
        
        if maior_score > 0.6:
            return melhor_match['resposta'], maior_score
        else:
            return None, maior_score


# Testes
if __name__ == "__main__":
    assistente = PythonHelper()
    
    perguntas_teste = [
        "Como faço um loop?",
        "O que é variável",
        "Qual a diferença entre list e tuple",
        "Como defino uma função",
        "Diferença entre == e is",
        "Como instalo Django",
        "Explique list comprehension",
        "Como faço um dicionário",
        "Qual é o sentido da vida",
        "Como trato erros"
    ]
    
    print("=" * 60)
    print("TESTE DO PYTHON HELPER")
    print("=" * 60)
    
    acertos = 0
    total = len(perguntas_teste)
    
    for pergunta in perguntas_teste:
        resposta, score = assistente.buscar_resposta(pergunta)
        
        if resposta:
            acertos += 1
            status = "✓ Acertou"
        else:
            status = "✗ Não sabe"
        
        print(f"\n📝 {pergunta}")
        print(f"   {status} (score: {score:.2f})")
        if resposta:
            print(f"   → {resposta[:80]}...")
    
    print("\n" + "=" * 60)
    print(f"RESULTADO: {acertos}/{total} acertos ({acertos/total*100:.0f}%)")
    print("=" * 60)
