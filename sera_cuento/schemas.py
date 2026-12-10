"""Public/model contracts. Structural validation does not establish correctness."""
from typing import Literal
from pydantic import BaseModel, ConfigDict, model_validator

class Finding(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    indicador: Literal["I-01","I-02","I-03","I-04","I-05","I-06","I-07","I-08"]
    evidencia: str
    explicacion: str
    limitaciones: str
    recomendacion: str

class ModelOutput(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    estado_analisis: Literal["evaluado","evidencia_insuficiente"]
    nivel_riesgo: Literal["bajo","medio","alto","indeterminado"]
    causa: str
    explicacion: str
    hallazgos: list[Finding]

    @model_validator(mode="after")
    def coherent_state(self):
        if (self.estado_analisis == "evidencia_insuficiente") != (self.nivel_riesgo == "indeterminado"):
            raise ValueError("inconsistent_state")
        if self.nivel_riesgo in ("medio","alto") and not self.hallazgos:
            raise ValueError("missing_findings")
        if self.nivel_riesgo == "bajo" and self.hallazgos:
            raise ValueError("low_with_findings")
        if self.estado_analisis == "evidencia_insuficiente" and not self.causa.strip():
            raise ValueError("missing_cause")
        return self
