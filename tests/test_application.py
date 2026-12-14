
import unittest
from pathlib import Path

import numpy as np

from backend.app import app


ROOT = Path(__file__).resolve().parent.parent


class TestQuantumMedAI(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        app.config["TESTING"] = True
        cls.client = app.test_client()

    # Test 1: Backend health
    def test_health(self):

        response = self.client.get("/api/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "healthy")

    # Test 2: Dataset information
    def test_dataset(self):

        response = self.client.get("/api/dataset")

        self.assertEqual(response.status_code, 200)

        data = response.json

        self.assertEqual(data["total_samples"], 569)
        self.assertEqual(data["original_features"], 30)
        self.assertEqual(data["processed_features"], 4)
        self.assertEqual(data["training_samples"], 455)
        self.assertEqual(data["testing_samples"], 114)
        self.assertEqual(data["missing_values"], 0)

    # Test 3: Model comparison
    def test_model_comparison(self):

        response = self.client.get("/api/summary")

        self.assertEqual(response.status_code, 200)

        for model in ["classical", "quantum"]:

            accuracy = response.json[model]["accuracy"]

            self.assertGreaterEqual(accuracy, 0)
            self.assertLessEqual(accuracy, 1)

    # Test 4: Quantum kernel validation
    def test_kernel_validation(self):

        response = self.client.get("/api/summary")

        validation = response.json["kernel_validation"]

        for key in [
            "symmetric",
            "unit_diagonal",
            "valid_range",
            "positive_semidefinite",
            "valid_shapes"
        ]:
            self.assertTrue(validation[key])

    # Test 5: Test sample availability
    def test_samples(self):

        response = self.client.get("/api/samples")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json["samples"]), 114)

    # Test 6: Live prediction consistency
    def test_live_prediction(self):

        metrics = ROOT / "results" / "metrics"

        with np.load(
            metrics / "classical_predictions.npz"
        ) as data:
            classical = data["y_pred"].copy()
            actual = data["y_test"].copy()

        with np.load(
            metrics / "quantum_predictions.npz"
        ) as data:
            quantum = data["y_pred"].copy()

        labels = {
            0: "Benign",
            1: "Malignant"
        }

        for sample_id in [0, 1, 50, 113]:

            with self.subTest(sample=sample_id):

                response = self.client.get(
                    f"/api/predict/{sample_id}"
                )

                self.assertEqual(response.status_code, 200)

                result = response.json

                self.assertEqual(
                    result["actual_class"],
                    labels[int(actual[sample_id])]
                )

                self.assertEqual(
                    result["classical"]["prediction"],
                    labels[int(classical[sample_id])]
                )

                self.assertEqual(
                    result["quantum"]["prediction"],
                    labels[int(quantum[sample_id])]
                )

    # Test 7: Invalid sample handling
    def test_invalid_sample(self):

        response = self.client.get("/api/predict/999")

        self.assertEqual(response.status_code, 404)

    # Helper for quantum circuit tests
    def simulate(self, operations):

        response = self.client.post(
            "/api/simulate",
            json={"operations": operations}
        )

        self.assertEqual(response.status_code, 200)

        result = response.json

        probabilities = [
            item["probability"]
            for item in result["outcomes"]
        ]

        self.assertAlmostEqual(
            sum(probabilities), 1.0, places=8
        )

        return probabilities, result

    # Test 8: Bell State
    def test_bell_state(self):

        probabilities, result = self.simulate([
            {"gate": "H", "qubit": 0},
            {"gate": "CX", "qubit": 0}
        ])

        np.testing.assert_allclose(
            probabilities,
            [0.5, 0, 0, 0.5],
            atol=1e-8
        )

        self.assertAlmostEqual(
            result["entanglement_entropy"],
            1.0,
            places=8
        )

    # Test 9: Superposition
    def test_superposition(self):

        probabilities, result = self.simulate([
            {"gate": "H", "qubit": 0},
            {"gate": "H", "qubit": 1}
        ])

        np.testing.assert_allclose(
            probabilities,
            [0.25, 0.25, 0.25, 0.25],
            atol=1e-8
        )

        self.assertAlmostEqual(
            result["entanglement_entropy"],
            0.0,
            places=8
        )

    # Test 10: Quantum interference
    def test_interference(self):

        probabilities, _ = self.simulate([
            {"gate": "H", "qubit": 0},
            {"gate": "Z", "qubit": 0},
            {"gate": "H", "qubit": 0}
        ])

        np.testing.assert_allclose(
            probabilities,
            [0, 1, 0, 0],
            atol=1e-8
        )

    # Test 11: Bit flip
    def test_bit_flip(self):

        probabilities, _ = self.simulate([
            {"gate": "X", "qubit": 0}
        ])

        np.testing.assert_allclose(
            probabilities,
            [0, 1, 0, 0],
            atol=1e-8
        )

    # Test 12: Invalid quantum gate
    def test_invalid_gate(self):

        response = self.client.post(
            "/api/simulate",
            json={
                "operations": [
                    {"gate": "INVALID", "qubit": 0}
                ]
            }
        )

        self.assertEqual(response.status_code, 400)

    # Test 13: Invalid qubit
    def test_invalid_qubit(self):

        response = self.client.post(
            "/api/simulate",
            json={
                "operations": [
                    {"gate": "H", "qubit": 5}
                ]
            }
        )

        self.assertEqual(response.status_code, 400)

    # Test 14: Research download
    def test_research_download(self):

        response = self.client.get(
            "/api/download/comparison"
        )

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            "attachment",
            response.headers.get("Content-Disposition", "")
        )

        self.assertIn(
            b"Classical SVM",
            response.data
        )

        response.close()

    # Test 15: Research images
    def test_research_images(self):

        assets = [
            "graphs/performance_comparison.png",
            "graphs/execution_time_comparison.png",
            "graphs/confusion_matrix_comparison.png",
            "graphs/classical_confusion_matrix.png",
            "graphs/quantum_confusion_matrix.png",
            "graphs/quantum_kernel_heatmap.png",
            "circuits/quantum_feature_map.png",
            "circuits/first_quantum_circuit.png"
        ]

        for asset in assets:

            with self.subTest(asset=asset):

                response = self.client.get(
                    f"/api/assets/{asset}"
                )

                self.assertEqual(
                    response.status_code, 200
                )

                self.assertEqual(
                    response.mimetype, "image/png"
                )

                response.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
