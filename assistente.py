import json
import unicodedata
from difflib import SequenceMatcher

class PythonHelper:
    def __init__(self, arquivo_conhecimento='data/base_conhecimento.json'):
        with open(arquivo_conhecimento, 'r', encoding='utf-8') as f:
            self.dados = json.load(f)
        self.topicos = self.dados['topicos']
    
    def normalizar_texto(self, texto):
        """Remove acentos e coloca em minúsculas"""
        texto = texto.lower()
        texto = unicodedata.normalize('NFD', texto)
        texto = ''.join(char for char in texto if unicodedata.category(char) != 'Mn')
        return texto
    
    def calcular_similaridade(self, texto1, texto2):
        """Calcula similaridade entre dois textos"""
        return SequenceMatcher(None, texto1, texto2).ratio()
    
    def buscar_resposta(self, pergunta):
        """Busca uma resposta para a pergunta"""
        pergunta_normalizada = self.normalizar_texto(pergunta)
        
        melhor_match = None
        maior_score = 0
        
        for topico in self.topicos:
            pergunta_base = self.normalizar_texto(topico['pergunta'])
            score = self.calcular_similaridade(pergunta_normalizada, pergunta_base)
            
            if score > maior_score:
                maior_score = score
                melhor_match = topico
        
        # Limiar de confiança
        if maior_score > 0.6:
            return melhor_match['resposta'], maior_score
        else:
            return None, maior_score
    
    def conversar(self):
        """Loop de conversa com o usuário"""
        print("\n🤖 Python Helper - Assistente de Dúvidas sobre Python")
        print("=" * 50)
        print("Digite sua dúvida sobre Python (ou 'sair' para encerrar)")
        print("=" * 50 + "\n")
        
        while True:
            pergunta = input("Você: ").strip()
            
            if pergunta.lower() == 'sair':
                print("\nAssistente: Até logo! Continue estudando Python! 🚀")
                break
            
            if not pergunta:
                print("Assistente: Por favor, digite uma pergunta\n")
                continue
            
            resposta, score = self.buscar_resposta(pergunta)
            
            if resposta:
                print(f"\nAssistente: {resposta}")
                print(f"(Confiança: {score:.1%})\n")
            else:
                print(f"\nAssistente: Desculpa, ainda não tenho informação sobre isso.")
                print("Tente perguntar sobre: variáveis, loops, funções, listas, dicionários, etc.\n")


if __name__ == "__main__":
    assistente = PythonHelper()
    assistente.conversar()
