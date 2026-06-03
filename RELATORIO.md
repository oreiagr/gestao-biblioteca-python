# Relatório de Testes e Feedback

## Metodologia de Testes
Os testes foram realizados manualmente navegando pelas opções da Interface de Linha de Comando (CLI).
- **Cenário 1:** Adição de 3 arquivos (2 PDFs de 2023, 1 ePUB de 2022). O sistema criou a estrutura de pastas `acervo_biblioteca/2023/pdf` e `acervo_biblioteca/2022/epub` corretamente.
- **Cenário 2:** Renomear um arquivo existente. Atualizou corretamente mantendo a extensão.
- **Cenário 3:** Tentar remover um arquivo inexistente. Sistema não quebrou e retornou mensagem de erro amigável.

## Feedback dos Bibliotecários (Usuários Finais)
Após a primeira versão, o sistema foi apresentado a 2 bibliotecários para testes de usabilidade.
- **Feedback 1:** "É muito fácil deletar um arquivo por engano."
- **Feedback 2:** "Gostamos da divisão por ano, facilita muito."

## Ajustes Incorporados
Com base no Feedback 1, foi implementada uma verificação de segurança na função `remover_documento()`. Agora, o sistema exige que o usuário digite 's' (sim) para confirmar a exclusão de um arquivo, evitando remoções acidentais.
