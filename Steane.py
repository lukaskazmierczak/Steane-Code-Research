import stim

circuit = stim.Circuit()
circuit.append_operation("H", [10,11,12])

circuit.append_operation("CNOT", [0,10])
circuit.append_operation("CNOT", [2,10])
circuit.append_operation("CNOT", [4,10])
circuit.append_operation("CNOT", [6,10])

circuit.append_operation("CNOT", [0,10])
circuit.append_operation("CNOT", [2,10])
circuit.append_operation("CNOT", [4,10])
circuit.append_operation("CNOT", [6,10])

circuit.append_operation("CNOT", [0,10])
circuit.append_operation("CNOT", [2,10])
circuit.append_operation("CNOT", [4,10])
circuit.append_operation("CNOT", [6,10])

circuit.append_operation("CNOT", [0,10])
circuit.append_operation("CNOT", [2,10])
circuit.append_operation("CNOT", [4,10])
circuit.append_operation("CNOT", [6,10])



print(circuit)
