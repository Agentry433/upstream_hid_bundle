// Decompile functions containing specific addresses.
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

public class DecompileContainingFunctions extends GhidraScript {

	private static final String[] TARGETS = {
		"004bd5b5",
		"004bd9a3",
		"004c10ba",
		"004c14a8",
		"004c1cb0",
		"00493e00",
		"00411fb0",
		"00465b90",
		"0047c410",
		"0047c380",
		"0047bff0"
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
			Function func = fm.getFunctionContaining(addr);
			println("=== containing " + raw + (func != null ? " -> " + func.getEntryPoint() + " " + func.getName() : "") + " ===");
			if (func == null) {
				continue;
			}

			DecompileResults result = decomp.decompileFunction(func, 120, monitor);
			if (!result.decompileCompleted()) {
				writeFile(new File(outputDir, raw + "_CONTAINING_ERROR.txt"),
					"Decompile failed for containing function of " + raw + ": " + result.getErrorMessage() + "\n");
				continue;
			}

			String code = result.getDecompiledFunction().getC();
			String filename = String.format("%s_containing_%s_%s.c", raw, func.getEntryPoint(), func.getName());
			writeFile(new File(outputDir, filename), code);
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
