import logging
import re
from contextlib import asynccontextmanager
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import AsyncIterator

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import ValidationError

from app.config import MODELS_DIR
from app.models import ModelEntry, ModelRegistry
from app.schemas import ModelResponse, PredictRequest, PredictResponse

logger = logging.getLogger(__name__)
templates = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))
RGB_INPUT = re.compile(r"^[+-]?\d+(?:\.\d{1,2})?$")


def create_app(models_dir: Path = MODELS_DIR) -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        app.state.registry = ModelRegistry.discover(models_dir)
        yield

    application = FastAPI(title="Colorimetry Inference", lifespan=lifespan)
    application.mount(
        "/static",
        StaticFiles(directory=str(Path(__file__).parent / "static")),
        name="static",
    )

    def registry(request: Request) -> ModelRegistry:
        return request.app.state.registry

    @application.get("/", response_class=HTMLResponse)
    async def index(request: Request) -> HTMLResponse:
        models = registry(request).list_models()
        selected_model = next((model.key for model in models if model.available), "")
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={"models": models, "selected_model": selected_model},
        )

    @application.post("/predict", response_class=HTMLResponse)
    async def predict_html(request: Request) -> HTMLResponse:
        form = await request.form()
        values = {name: str(form.get(name, "")).strip() for name in ("model", "r", "g", "b")}
        errors: dict[str, str] = {}
        numbers: dict[str, float] = {}

        for channel in ("r", "g", "b"):
            raw = values[channel]
            if not raw or not RGB_INPUT.fullmatch(raw):
                errors[channel] = f"{channel.upper()} must be 0–255 with at most 2 decimals"
                continue
            try:
                number = Decimal(raw)
            except InvalidOperation:
                errors[channel] = f"{channel.upper()} must be 0–255 with at most 2 decimals"
                continue
            if not number.is_finite() or not 0 <= number <= 255:
                errors[channel] = f"{channel.upper()} must be 0–255 with at most 2 decimals"
                continue
            numbers[channel] = float(number)

        reg = registry(request)
        selected = reg.models.get(values["model"])
        if selected is None:
            errors["form"] = "Select a known model"
        elif not selected.available:
            errors["form"] = f"{selected.label} is unavailable: {selected.reason}"

        if errors:
            return templates.TemplateResponse(
                request=request,
                name="_result.html",
                context={"errors": errors, "values": values},
                status_code=200,
            )

        try:
            model, value = reg.predict(
                values["model"], numbers["r"], numbers["g"], numbers["b"]
            )
        except Exception:
            logger.exception("HTML inference failed for model %s", values["model"])
            return templates.TemplateResponse(
                request=request,
                name="_result.html",
                context={
                    "error": "Prediction failed. Please try again.",
                    "values": values,
                },
                status_code=200,
            )

        return templates.TemplateResponse(
            request=request,
            name="_result.html",
            context={"result": (model, value), "values": values},
        )

    @application.get("/api/models", response_model=list[ModelResponse])
    async def list_models(request: Request) -> list[ModelEntry]:
        return registry(request).list_models()

    @application.post("/api/predict", response_model=PredictResponse)
    async def predict_api(payload: PredictRequest, request: Request) -> PredictResponse:
        reg = registry(request)
        model = reg.models.get(payload.model)
        if model is None:
            raise HTTPException(status_code=404, detail="Unknown model")
        if not model.available:
            raise HTTPException(
                status_code=409,
                detail=f"Model unavailable: {model.reason}",
            )
        try:
            model, value = reg.predict(payload.model, payload.r, payload.g, payload.b)
        except Exception:
            logger.exception("API inference failed for model %s", payload.model)
            raise HTTPException(status_code=500, detail="Prediction failed") from None
        return PredictResponse(
            model=model.key,
            label=model.label,
            value=value,
            unit=model.unit,
        )

    @application.get("/healthz")
    async def health(request: Request) -> dict[str, int | str]:
        available = sum(model.available for model in registry(request).list_models())
        return {"status": "ok", "models_available": available}

    return application


app = create_app()

