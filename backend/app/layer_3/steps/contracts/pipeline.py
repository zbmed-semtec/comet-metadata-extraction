import logging
from app.layer_2.contracts.pipeline import ExtractionPipeline
from app.layer_2.contracts.step import ExtractionContext, ExtractionState

logger = logging.getLogger(__name__)

class ExtractionPipelineRunner:
    """Implements app.layer_2.contracts.pipeline.PipelineRunner (structural typing, no inheritance needed)."""
    def run(self, pipeline: ExtractionPipeline, context : ExtractionContext, state : ExtractionState) -> ExtractionState:
        current = state
        errors  = dict()
        for step in pipeline.steps:
            try:
                return_state = step.extract(context, current)
                if return_state is None:
                    raise ValueError(f"step '{step.name}' returned None instead of ExtractionState")
                else:
                    current = return_state
            except Exception as exp:
                logger.exception("step '%s' failed during extraction", step.name)
                errors[step.name] = str(exp)
        current.errors = errors
        return current