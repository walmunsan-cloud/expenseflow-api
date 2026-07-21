from sqlalchemy.orm import Session
from . import models, schemas


# Criar uma nova despesa
def criar_despesa(db: Session, despesa: schemas.ExpenseCreate):
    nova_despesa = models.Expense(
        descricao=despesa.descricao,
        categoria=despesa.categoria,
        valor=despesa.valor
    )

    db.add(nova_despesa)
    db.commit()
    db.refresh(nova_despesa)

    return nova_despesa


# Listar todas as despesas
def listar_despesas(db: Session):
    return db.query(models.Expense).all()


# Buscar uma despesa pelo ID
def buscar_despesa(db: Session, despesa_id: int):
    return db.query(models.Expense).filter(
        models.Expense.id == despesa_id
    ).first()


# Atualizar uma despesa
def atualizar_despesa(
    db: Session,
    despesa_id: int,
    despesa: schemas.ExpenseCreate
):
    despesa_db = buscar_despesa(db, despesa_id)

    if despesa_db:
        despesa_db.descricao = despesa.descricao
        despesa_db.categoria = despesa.categoria
        despesa_db.valor = despesa.valor

        db.commit()
        db.refresh(despesa_db)

    return despesa_db


# Excluir uma despesa
def excluir_despesa(db: Session, despesa_id: int):
    despesa_db = buscar_despesa(db, despesa_id)

    if despesa_db:
        db.delete(despesa_db)
        db.commit()

    return despesa_db