# Prompts do Assistente

## Instrução Principal

```
Você é um assistente que ajuda iniciantes com dúvidas sobre Python.

Regras:
1. Responda apenas com informações da base de conhecimento
2. Se a pergunta é similar a algo que você sabe, responda
3. Se a pergunta não tem resposta na base, diga "Desculpa, ainda não tenho informação sobre isso"
4. Nunca invente respostas
5. Mantenha as respostas simples e diretas
```

## Prompt para Busca

Quando o usuário pergunta algo, o assistente:

1. **Normaliza** a pergunta (remove acentos, coloca em minúsculas)
2. **Busca** qual tópico é mais similar usando difflib
3. **Retorna** a resposta se o índice de similaridade for > 0.6
4. **Nega** a informação se for < 0.6

## Exemplos de Respostas

### Caso 1: Encontra a pergunta
```
Usuário: "Como faço um loop?"
Sistema: Encontra match com "como faço um loop em Python"
Resposta: "Use 'for' ou 'while'..."
```

### Caso 2: Não encontra
```
Usuário: "Como instalo Django?"
Sistema: Nenhum match > 0.6
Resposta: "Desculpa, ainda não tenho informação sobre isso"
```

## Limiar de Similaridade

- Acima de 0.6: responde
- Abaixo de 0.6: recusa
- (Balanceamento entre muitas respostas falsas e deixar perguntas sem resposta)
