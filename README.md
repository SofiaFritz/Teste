# Catálogo de Heróis (Python + IA)

---

Repositório dedicado aos meus estudos de **Python** aplicados à estruturação, busca e formatação de dados (com exemplos práticos de consulta de personagens de Overwatch e testes unitários).

---

## Estrutura do Repositório

* `overwatch_info.py` — Script principal com a base de 54 personagens (`Tanque`, `Dano` e `Suporte`), normalização de texto, busca e formatação de saída.
* `test_overwatch_info.py` — Testes unitários usando `unittest` para validar busca sem acentos, personagens inexistentes e campos formatados.
* `README.md` — Documentação do repositório.

---

## Principais Tópicos Abordados

* **Estruturas de dados:** listas (`[]`), dicionários (`{}`) e listas de dicionários representando cada personagem e suas habilidades.
* **Normalização de strings:** uso de `unicodedata` (`NFKD`, `combining`), `.casefold()` e `.strip()` para ignorar acentos, maiúsculas e espaços extras.
* **Funções e fluxo de execução:** definição com `def`, busca com `next()` e geradores, laço `while`, condicionais (`if` / `continue` / `break`) e proteção com `if __name__ == "__main__":`.
* **Testes unitários:** criação de casos de teste com `unittest.TestCase` e asserções (`assertIsNotNone`, `assertEqual`, `assertIsNone`, `assertIn`).

---

## Execução

```bash
python overwatch_info.py
python -m unittest test_overwatch_info.py

```
