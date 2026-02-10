from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import uuid

class AgentInput(BaseModel):
    id: uuid.UUID = Field(description="Identificador único do agente")
    query: str = Field(description="Consulta ou pergunta a ser respondida pelo agente")
    context: str = Field(description="Contexto adicional para ajudar o agente a responder à consulta")
    document_ids: List[str] = Field(default_factory=list, description="Lista de IDs de documentos relevantes para a consulta")
    company: Optional[str] = Field(default=None, description="Nome da empresa relacionada à consulta, se aplicável")
    time_period: Optional[str] = Field(default=None, description="Período de tempo relevante para a consulta, se aplicável")

class AgentOutput(BaseModel):
    id: uuid.UUID = Field(description="Identificador único do resultado do agente")
    result: dict = Field(default_factory=dict, description="Resultado da consulta processada pelo agente")
    reasoning: str = Field(description="Raciocínio ou explicação do agente sobre como chegou ao resultado")
    sources: List[str] = Field(default_factory=list, description="Lista de fontes ou documentos utilizados pelo agente para chegar ao resultado")
    confidence: float = Field(description="Nível de confiança do agente no resultado, entre 0 e 1")
    error: Optional[str] = Field(default=None, description="Mensagem de erro, caso o agente tenha encontrado algum problema durante o processamento da consulta")

class ExtractionResult(AgentOutput):
    id: uuid.UUID = Field(description="Identificador único do resultado do agente")
    result: Dict[str, Any] = Field(
        default_factory=dict,
        json_schema_extra={
            "metrics": dict,
            "period": str,
            "company": str,
        },
        description="Resultado da extração de métricas, incluindo os valores extraídos, o período de tempo e a empresa relacionada"
    )

class SentimentResult(AgentOutput):
    result: Dict[str, Any] = Field(
        default_factory=dict,
        json_schema_extra={
            "sentiment": str,
            "risks": List[str],
            "red_flags": List[str],
            "references": List[str],
        },
        description="Resultado da análise de sentimento, incluindo o sentimento geral, riscos identificados, red flags e referências utilizadas para a análise"
    )

class QAResult(AgentOutput):
    result: Dict[str, Any] = Field(
        default_factory=dict,
        json_schema_extra={
            "answer": str,
            "chain_of_thought": List[str],
        },
        description= "Resultado da resposta a uma pergunta, incluindo a resposta final e o raciocínio passo a passo (chain of thought) utilizado pelo agente para chegar à resposta"
    )


class Chunk(BaseModel):
    id: int
    text: str
    page: int
    metadata: dict[str, Any]

class Document(BaseModel):
    id: uuid.UUID
    filename: str
    total_pages: int
    processing_time: float
    chunks: List[Chunk]
