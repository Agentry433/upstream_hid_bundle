# Dump decompilation for specific function entry addresses.
#@category SmartMonitor

from ghidra.app.decompiler import DecompInterface


TARGETS = [
    "0040f6a0",
    "0047ecf0",
    "004be1a0",
    "004c0a90",
]


def main():
    if currentProgram is None:
        print("No program loaded")
        return

    decomp = DecompInterface()
    decomp.openProgram(currentProgram)
    fm = currentProgram.getFunctionManager()

    for raw in TARGETS:
        addr = toAddr(raw)
        func = fm.getFunctionAt(addr)
        if func is None:
            print("=== %s ===" % raw)
            print("Function not found\n")
            continue

        print("=== %s %s ===" % (raw, func.getName()))
        result = decomp.decompileFunction(func, 120, monitor)
        if not result.decompileCompleted():
            print("Decompile failed: %s\n" % result.getErrorMessage())
            continue

        print(result.getDecompiledFunction().getC())
        print("")


if __name__ == "__main__":
    main()
