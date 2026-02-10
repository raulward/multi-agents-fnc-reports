# Decisões Técnicas da Arquitetura

## 1. Framework de Agentes: **LangGraph**

**Motivo**: O LangGraph oferce maior explicabilidade e controle na orquestração e manipulação de estado de agentes.

**Trade-offs**: O framework é mais verboso, porém é mais debugável, bem como permite maior controle no fluxo.

## 2. Vector Store: Chroma

**Motivo**: O Chroma é executado em ambiente local (controlado conforme requisitado no teste). Além disso, é open-source e possui metadados e filtragem nativos.

**Trade-offs**: Possui menor escalabilidade e não possui backup em nuvem.

## 3. LLM Provider: Anthropic Claude 3.5 Sonnet e GPT 4.0o-mini


## 4. Estratégia de chunking

Serão aplicadas 3 tipos de estratégias para os documentos identificados:
1. **Earning reports**:
2. **Atas de reunião**:
3. **Transcripts**:
