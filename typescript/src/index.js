"use strict";
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
Object.defineProperty(exports, "__esModule", { value: true });
const generator_1 = __importDefault(require("./generator"));
const insertion_sort_1 = __importDefault(require("./algos/insertion_sort"));
const quick_sort_1 = __importDefault(require("./algos/quick_sort"));
const merge_sort_1 = __importDefault(require("./algos/merge_sort"));
function main() {
    const args = process.argv.slice(2);
    if (args.length !== 3) {
        console.error("Usage: node main.js <algo> <order> <size>");
        process.exit(1);
    }
    const [algo, order, sizeStr] = args;
    const size = parseInt(sizeStr, 10);
    if (isNaN(size) || size <= 0) {
        console.error("Invalid size parameter.");
        process.exit(1);
    }
    const array = (0, generator_1.default)(size, order);
    if (!array) {
        console.error("Invalid order type.");
        process.exit(1);
    }
    switch (algo) {
        case "i":
            (0, insertion_sort_1.default)(array);
            break;
        case "q":
            (0, quick_sort_1.default)(array);
            break;
        case "m":
            (0, merge_sort_1.default)(array);
            break;
        default:
            console.error("Invalid algorithm type.");
            process.exit(1);
    }
}
main();
