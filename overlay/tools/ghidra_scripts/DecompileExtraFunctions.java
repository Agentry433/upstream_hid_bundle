// Dump decompilation for additional SmartMonitor functions.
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

public class DecompileExtraFunctions extends GhidraScript {

	private static final String[] TARGETS = {
		"004b8d80",
		"004b8e20",
		"004b8e90",
		"004b8f10",
		"0047c880",
		"00494900",
		"004b9060",
		"0047cff0",
		"00465a80",
		"00472500",
		"0047e930",
		"004ccc40",
		"004ccc70",
		"004fc570",
		"0047ceb0",
		"0047cdc0",
		"0047cc70",
		"0047bfb0",
		"0047bfd0",
		"004ba550"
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
				writeFile(new File(outputDir, raw + "_NOT_FOUND.txt"), "Function not found\n");
				continue;
			}

			DecompileResults result = decomp.decompileFunction(func, 120, monitor);
			if (!result.decompileCompleted()) {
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
