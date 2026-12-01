from fastapi import FastAPI, HTTPException

import httpx

from app.schemas import ChatRequest, ChatResponse
from app.services import generate_ai_response


app = FastAPI(
    title="GenAI Prompt API",
    description="An asynchronous AI API built using FastAPI",
    version="1.0.0"
)


@app.get("/")
async def home():

    return {
        "message": "Welcome to GenAI Prompt API",
        "status": "running"
    }


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:

        result = await generate_ai_response(
            prompt=request.prompt,
            model=request.model
        )

        return ChatResponse(
            success=True,
            prompt=request.prompt,
            response=result,
            model=request.model
        )

    except ValueError as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    except httpx.TimeoutException:

        raise HTTPException(
            status_code=504,
            detail="LLM provider request timed out"
        )

    except httpx.HTTPStatusError as error:

        status = error.response.status_code

        if status == 429:
            raise HTTPException(
                status_code=503,
                detail="LLM provider rate limit reached"
            )

        raise HTTPException(
            status_code=502,
            detail="LLM provider returned an error"
        )

    except httpx.RequestError:

        raise HTTPException(
            status_code=503,
            detail="Unable to connect to LLM provider"
        )

    except (KeyError, IndexError, TypeError):

        raise HTTPException(
            status_code=502,
            detail="Invalid response received from LLM provider"
        )