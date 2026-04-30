// Dump decompilation for specific function entry addresses.
//@category SmartMonitor

import java.io.File;
import java.io.FileWriter;
import java.io.IOException;

import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileOptions;
import ghidra.app.decompiler.DecompileResults;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionManager;

public class DecompileFunctions extends GhidraScript {

	private static final String[] TARGETS = {
		"0040f6a0",
		"0047ecf0",
		"004be1a0",
		"004c0a90",
		"004c2780",
		"004c8f70",
		"004b7c30",
		"004a98f0",
		"00495500",
		"0049fd20",
		"004911e0"
	};

	private static final String OUTPUT_DIR = "/tmp/ghidra_decomp";

	@Override
	public void run() throws Exception {
		if (currentProgram == null) {
			println("No program loaded");
			return;
		}

		DecompInterface decomp = new DecompInterface();
		DecompileOptions options = new DecompileOptions();
		decomp.setOptions(options);
		decomp.toggleCCode(true);
		decomp.toggleSyntaxTree(true);
		decomp.openProgram(currentProgram);
		FunctionManager fm = currentProgram.getFunctionManager();
		File outputDir = new File(OUTPUT_DIR);
		if (!outputDir.exists() && !outputDir.mkdirs()) {
			throw new IOException("Could not create output directory: " + OUTPUT_DIR);
		}

		for (String raw : TARGETS) {
			Address addr = toAddr(raw);
			Function func = fm.getFunctionAt(addr);
			println("=== " + raw + (func != null ? " " + func.getName() : "") + " ===");
			if (func == null) {
				println("Function not found\n");
				continue;
			}

			DecompileResults result = decomp.decompileFunction(func, 120, monitor);
			if (!result.decompileCompleted()) {
				println("Decompile failed: " + result.getErrorMessage() + "\n");
				writeFile(new File(outputDir, raw + "_ERROR.txt"),
					"Decompile failed for " + raw + ": " + result.getErrorMessage() + "\n");
				continue;
			}

			String code = result.getDecompiledFunction().getC();
			writeFile(new File(outputDir, raw + "_" + func.getName() + ".c"), code);
			println(code);
			println("");
		}
	}

	private void writeFile(File file, String content) throws IOException {
		try (FileWriter writer = new FileWriter(file)) {
			writer.write(content);
		}
	}
}
