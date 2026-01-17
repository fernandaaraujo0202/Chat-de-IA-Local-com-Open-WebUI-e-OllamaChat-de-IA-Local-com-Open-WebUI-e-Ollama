## Descrição
Projeto de estudos utilizando Python e LangChain para experimentos com LLMs.


## Como executar

    streamlit run gemma3_1b.py 

### Pré-requisitos
- Python 3.10+
- Modelo `gemma3:1b` baixado
- Ollama instalado e em execução

### Instalação
```bash

ollama pull gemma3:1b

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

