import { EditorView, basicSetup } from "https://esm.sh/codemirror@6.0.2";
import { StreamLanguage } from "https://esm.sh/@codemirror/language";

const myLanguage = StreamLanguage.define({

    token(stream) {

        // Whitespace
        if (stream.eatSpace()) return null;

        // Keywords
        if (stream.match(/^(title|function|if|elif|else|while|for|options|IO)\b/)) {
            return "keyword";
        }

        // Numbers
        if (stream.match(/^\d+/)) {
            return "number";
        }

        // Strings
        if (stream.match(/^"[^"]*"/)) {
            return "string";
        }

        // Identifiers
        if (stream.match(/^[a-zA-Z_][a-zA-Z0-9_]*/)) {
            return "variableName";
        }

        // Operators
        if (stream.match(/^[=+\-*/<>!]+/)) {
            return "operator";
        }

        // Brackets
        if (stream.match(/^[{}()[\]]/)) {
            return "bracket";
        }

        // Punctuation
        if (stream.match(/^[;,.:]/)) {
            return "punctuation";
        }

        // Anything else
        stream.next();
        return null;
    }

});

const view = new EditorView({
    doc: `title = test functions;

function : testShoeCondition () {
    if (shoes in good condition) {
        put on shoes;
    } else {
        buy new shoes;
    }
}

testShoeCondition();`,
    extensions: [
        basicSetup,
        myLanguage
    ],

    parent: document.getElementById("editor")
});