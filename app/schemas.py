from pydantic import BaseModel


class ExpenseCreate(BaseModel):
    descricao: str
    categoria: str
    valor: float


class Expense(BaseModel):
    id: int
    descricao: str
    categoria: str
    valor: float

    class Config:
        from_attributes = True