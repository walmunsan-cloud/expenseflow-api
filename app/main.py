from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from .database import SessionLocal, engine
from . import models, schemas, crud


models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="ExpenseFlow API")


# Conexão com banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Rota inicial
@app.get("/")
def inicio():
    return {
        "mensagem": "ExpenseFlow API funcionando!"
    }


# Criar despesa
@app.post("/despesas/", response_model=schemas.Expense)
def criar_despesa(
    despesa: schemas.ExpenseCreate,
    db: Session = Depends(get_db)
):
    return crud.criar_despesa(db, despesa)


# Listar despesas
@app.get("/despesas/", response_model=list[schemas.Expense])
def listar_despesas(
    db: Session = Depends(get_db)
):
    return crud.listar_despesas(db)


# Buscar despesa por ID
@app.get("/despesas/{despesa_id}", response_model=schemas.Expense)
def buscar_despesa(
    despesa_id: int,
    db: Session = Depends(get_db)
):
    despesa = crud.buscar_despesa(db, despesa_id)

    if not despesa:
        raise HTTPException(
            status_code=404,
            detail="Despesa não encontrada"
        )

    return despesa


# Atualizar despesa
@app.put("/despesas/{despesa_id}", response_model=schemas.Expense)
def atualizar_despesa(
    despesa_id: int,
    despesa: schemas.ExpenseCreate,
    db: Session = Depends(get_db)
):
    despesa_atualizada = crud.atualizar_despesa(
        db,
        despesa_id,
        despesa
    )

    if not despesa_atualizada:
        raise HTTPException(
            status_code=404,
            detail="Despesa não encontrada"
        )

    return despesa_atualizada


# Excluir despesa
@app.delete("/despesas/{despesa_id}")
def excluir_despesa(
    despesa_id: int,
    db: Session = Depends(get_db)
):
    despesa_excluida = crud.excluir_despesa(
        db,
        despesa_id
    )

    if not despesa_excluida:
        raise HTTPException(
            status_code=404,
            detail="Despesa não encontrada"
        )

    return {
        "mensagem": "Despesa excluída com sucesso"
    }