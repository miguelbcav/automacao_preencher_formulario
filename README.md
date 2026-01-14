# 🤖 Automação de Formulários Web – Selenium + Python

Este projeto foi criado com o objetivo de **demonstrar conhecimento prático em automação web**, utilizando **Python e Selenium**, aplicando boas práticas como **Programação Orientada a Objetos (POO)**, espera explícita e organização de código.

Ele automatiza o preenchimento completo de um formulário online real.

---

## 🎯 Objetivo do projeto

Este projeto existe para mostrar que eu sei:

- automatizar interações reais em navegadores
- trabalhar com **Selenium WebDriver**
- lidar corretamente com **elementos dinâmicos**
- usar **Expected Conditions (EC)** em vez de `sleep`
- estruturar automações de forma limpa e reutilizável
- aplicar **classes e métodos** para evitar código repetido

Ou seja: **não é um script improvisado**, é uma base de automação profissional.

---

## 🧠 O que este projeto demonstra tecnicamente

### ✅ Automação Web com Selenium
- abertura e controle do navegador
- preenchimento de inputs
- clique em radio buttons e checkboxes
- upload de arquivos
- seleção de opções em dropdowns
- envio de formulário

---

### ✅ Uso correto de Expected Conditions (EC)
O projeto utiliza **esperas explícitas**, garantindo estabilidade:

```python
EC.visibility_of_element_located
EC.element_to_be_clickable
EC.presence_of_element_located
