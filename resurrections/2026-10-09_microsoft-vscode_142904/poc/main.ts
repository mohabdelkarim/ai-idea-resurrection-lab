import * as fs from "fs";
import * as path from "path";

/**
 * Minimal representation of a text edit.
 */
interface TextEdit {
    start: number; // offset in the document
    end: number;   // offset in the document
    newText: string;
}

/**
 * Existing VS Code formatting provider interface (simplified).
 */
interface IFormatter {
    /**
     * Compute edits for the given document content.
     */
    provideFormattingEdits(document: string): Promise<TextEdit[]>;
}

/**
 * Aggregates multiple TextEdit arrays into a single non‑overlapping list.
 * Uses a simple last‑writer‑wins strategy.
 */
class TextEditAggregator {
    private edits: TextEdit[] = [];

    /**
     * Add a batch of edits, overriding any overlapping previous edits.
     */
    addEdits(newEdits: TextEdit[]): void {
        for (const ne of newEdits) {
            // Remove overlapping edits
            this.edits = this.edits.filter(e => e.end <= ne.start || e.start >= ne.end);
            this.edits.push(ne);
        }
        // Keep edits sorted by start offset
        this.edits.sort((a, b) => a.start - b.start);
    }

    /**
     * Apply aggregated edits to the original document and return the result.
     */
    apply(document: string): string {
        let result = "";
        let lastIndex = 0;
        for (const edit of this.edits) {
            result += document.slice(lastIndex, edit.start) + edit.newText;
            lastIndex = edit.end;
        }
        result += document.slice(lastIndex);
        return result;
    }
}

/**
 * Simple conflict resolver – currently just a placeholder for extensibility.
 */
class ConflictResolver {
    resolve(edits: TextEdit[]): TextEdit[] {
        // In a real implementation we could merge, warn, etc.
        // Here we return the edits unchanged (last‑writer‑wins is handled by aggregator).
        return edits;
    }
}

/**
 * FormatterChain holds an ordered list of formatters and runs them sequentially.
 */
class FormatterChain implements IFormatter {
    private formatters: IFormatter[];
    private resolver: ConflictResolver;

    constructor(formatters: IFormatter[]) {
        this.formatters = formatters;
        this.resolver = new ConflictResolver();
    }

    async provideFormattingEdits(document: string): Promise<TextEdit[]> {
        const aggregator = new TextEditAggregator();
        let currentDoc = document;
        for (const fmt of this.formatters) {
            try {
                const rawEdits = await fmt.provideFormattingEdits(currentDoc);
                const resolved = this.resolver.resolve(rawEdits);
                aggregator.addEdits(resolved);
                currentDoc = aggregator.apply(currentDoc);
            } catch (e) {
                console.error(\`Formatter failed: \${e}\`);
                // Continue with next formatter despite errors
            }
        }
        // Return the final aggregated edits relative to the original document
        return aggregator['edits']; // accessing private for demo purposes
    }
}

/**
 * Mock formatter that upper‑cases a range.
 */
class UpperCaseFormatter implements IFormatter {
    async provideFormattingEdits(document: string): Promise<TextEdit[]> {
        const start = document.indexOf("function");
        if (start === -1) {
            return [];
        }
        const end = start + "function".length;
        return [{ start, end, newText: "FUNCTION" }];
    }
}

/**
 * Mock formatter that adds a trailing newline.
 */
class NewlineFormatter implements IFormatter {
    async provideFormattingEdits(document: string): Promise<TextEdit[]> {
        if (document.endsWith("
")) {
            return [];
        }
        return [{ start: document.length, end: document.length, newText: "
" }];
    }
}

/**
 * Demo: read a file, run the formatter chain, and write back.
 */
async function demo(filePath: string) {
    try {
        const absolute = path.resolve(filePath);
        const content = await fs.promises.readFile(absolute, "utf8");
        const chain = new FormatterChain([new UpperCaseFormatter(), new NewlineFormatter()]);
        const edits = await chain.provideFormattingEdits(content);
        const aggregator = new TextEditAggregator();
        aggregator.addEdits(edits);
        const formatted = aggregator.apply(content);
        await fs.promises.writeFile(absolute, formatted, "utf8");
        console.log(\`Formatted file: \${absolute}\`);
    } catch (err) {
        console.error(\`Error during formatting: \${err}\`);
        process.exit(1);
    }
}

// Run demo if this script is executed directly
if (require.main === module) {
    const args = process.argv.slice(2);
    if (args.length !== 1) {
        console.error("Usage: node formatterChainDemo.js <file>");
        process.exit(1);
    }
    demo(args[0]);
}
