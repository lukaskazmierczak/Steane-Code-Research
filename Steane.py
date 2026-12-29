import stim

circuit = stim.Circuit()
#adds an error to the first qubit
circuit.append_operation("X", [6])
#check for Z errors
circuit.append_operation("CNOT", [0,10])
circuit.append_operation("CNOT", [2,10])
circuit.append_operation("CNOT", [4,10])
circuit.append_operation("CNOT", [6,10])

circuit.append_operation("CNOT", [1,11])
circuit.append_operation("CNOT", [2,11])
circuit.append_operation("CNOT", [5,11])
circuit.append_operation("CNOT", [6,11])

circuit.append_operation("CNOT", [3,12])
circuit.append_operation("CNOT", [4,12])
circuit.append_operation("CNOT", [5,12])
circuit.append_operation("CNOT", [6,12])

#check for X errors
circuit.append_operation("H", [7])
circuit.append_operation("CNOT", [7,0])
circuit.append_operation("CNOT", [7,2])
circuit.append_operation("CNOT", [7,4])
circuit.append_operation("CNOT", [7,6])
circuit.append_operation("H", [7])

circuit.append_operation("H", [8])
circuit.append_operation("CNOT", [8,1])
circuit.append_operation("CNOT", [8,2])
circuit.append_operation("CNOT", [8,5])
circuit.append_operation("CNOT", [8,6])
circuit.append_operation("H", [8])

circuit.append_operation("H", [9])
circuit.append_operation("CNOT", [9,3])
circuit.append_operation("CNOT", [9,4])
circuit.append_operation("CNOT", [9,5])
circuit.append_operation("CNOT", [9,6])
circuit.append_operation("H", [9])

circuit.append_operation("M", [7])
circuit.append_operation("M", [8])
circuit.append_operation("M", [9])
circuit.append_operation("M", [10])
circuit.append_operation("M", [11])
circuit.append_operation("M", [12])

print(circuit)
print(circuit.compile_sampler().sample(1))

