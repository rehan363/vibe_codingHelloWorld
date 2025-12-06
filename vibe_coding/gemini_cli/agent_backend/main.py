import os
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
import uvicorn

from agent_backend.agent import MartAgent, OrderAgent, InvoiceAgent

# Initialize FastAPI app
app = FastAPI()

# Initialize agents globally
mart_agent = MartAgent()
order_agent = OrderAgent()
invoice_agent = InvoiceAgent()

# Pydantic models for request bodies
class AssistRequest(BaseModel):
    query: str

class OrderRequest(BaseModel):
    customer_request: str

class InvoiceRequest(BaseModel):
    order_details: str

@app.get("/mart/greet")
async def greet_customer():
    """Endpoint for the MartAgent to greet a customer."""
    if "OPENAI_API_KEY" not in os.environ:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="OPENAI_API_KEY not set")
    try:
        response = mart_agent.greet()
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@app.post("/mart/assist")
async def assist_customer(request: AssistRequest):
    """Endpoint for the MartAgent to assist a customer with a query."""
    if "OPENAI_API_KEY" not in os.environ:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="OPENAI_API_KEY not set")
    try:
        response = mart_agent.assist_customer(request.query)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@app.post("/order/take")
async def take_order(request: OrderRequest):
    """Endpoint for the OrderAgent to take a customer order."""
    if "OPENAI_API_KEY" not in os.environ:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="OPENAI_API_KEY not set")
    try:
        response = order_agent.take_order(request.customer_request)
        return {"order_details": response}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@app.post("/invoice/create")
async def create_invoice(request: InvoiceRequest):
    """Endpoint for the InvoiceAgent to create an invoice."""
    if "OPENAI_API_KEY" not in os.environ:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="OPENAI_API_KEY not set")
    try:
        response = invoice_agent.create_invoice(request.order_details)
        return {"invoice": response}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)