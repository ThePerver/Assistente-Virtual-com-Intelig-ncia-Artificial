# Documentação do Assistente Virtual

## Objetivo

Ajudar iniciantes a tirar dúvidas sobre Python, respondendo com base em uma base de conhecimento.

## Para Quem Serve

Pessoas que estão começando a aprender Python e têm dúvidas rápidas sobre conceitos básicos.

## Como Ele Se Comporta

1. **Recebe uma pergunta** do usuário
2. **Busca na base de conhecimento** se tem algo similar
3. **Retorna a resposta** se encontrou algo parecido
4. **Avisa se não sabe** se não encontrou a informação

## Fluxo Principal

```
Usuário faz pergunta
        ↓
Processa a pergunta (remove acentos, maiúsculas)
        ↓
Busca similaridade com tópicos conhecidos
        ↓
Se encontrou: retorna resposta
Se não achou: "Desculpa, não tenho essa informação"
```

## Limitações

- Só responde perguntas que tem na base de dados
- Não cria respostas novas
- Não entende perguntas muito diferentes
- Não tem context das perguntas anteriores

## Tecnologias Usadas

- Python 3
- JSON (armazenamento dos dados)
- difflib (para encontrar similaridade entre strings)
