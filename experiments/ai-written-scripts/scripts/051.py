# packages: onnxruntime onnx numpy
# task: build an ONNX model and run inference
import numpy as np
import onnx
import onnxruntime as ort
from onnx import TensorProto, helper, numpy_helper

W = numpy_helper.from_array(np.array([[1.0, -1.0], [0.5, 2.0], [0.0, 1.0]], dtype=np.float32), name="W")
B = numpy_helper.from_array(np.array([0.1, -0.2], dtype=np.float32), name="B")

X = helper.make_tensor_value_info("X", TensorProto.FLOAT, ["batch", 3])
Y = helper.make_tensor_value_info("Y", TensorProto.FLOAT, ["batch", 2])

nodes = [
    helper.make_node("Gemm", ["X", "W", "B"], ["logits"]),
    helper.make_node("Softmax", ["logits"], ["Y"], axis=1),
]
graph = helper.make_graph(nodes, "classifier", [X], [Y], initializer=[W, B])
model = helper.make_model(graph, opset_imports=[helper.make_opsetid("", 17)])
model.ir_version = 9
onnx.checker.check_model(model)
onnx.save(model, "classifier.onnx")

options = ort.SessionOptions()
options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
options.intra_op_num_threads = 1
session = ort.InferenceSession("classifier.onnx", sess_options=options, providers=["CPUExecutionProvider"])

for inp in session.get_inputs():
    print("input", inp.name, inp.shape, inp.type)

batch = np.random.default_rng(0).random((4, 3)).astype(np.float32)
probs = session.run(None, {"X": batch})[0]
print(probs.round(3))
print("classes:", probs.argmax(axis=1))
print("available providers:", ort.get_available_providers())
