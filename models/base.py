from typing import Any, Dict, Protocol


# Adapter Design Pattern
class Model(Protocol):
    """
    • 	Input: features
    • 	Output: scores/predictions
    """

    def predict(self, features: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
        pass
