import argparse
import sys
from pathlib import Path

from extractor.python_extractor import PythonExtractor
from extractor.c_extractor import CExtractor
from extractor.cpp_extractor import CppExtractor
from extractor.java_extractor import JavaExtractor
from extractor.javascript_extractor import JavaScriptExtractor
from extractor.typescript_extractor import TypeScriptExtractor

from extractor_utils import collect_docstrings_in_project, collect_all_docstrings_in_project, save_docstrings_to_json
from logger import logger

# Dictionary mapping language names to extractors
EXTRACTORS = {
    'python': PythonExtractor(),
    'c': CExtractor(),
    'cpp': CppExtractor(),
    'java': JavaExtractor(),
    'javascript': JavaScriptExtractor(),
    'typescript': TypeScriptExtractor(),
}

def main():
    parser = argparse.ArgumentParser(description="Extract docstrings from a project directory.")
    parser.add_argument(
        'input_dir',
        type=str,
        help="Path to the input directory containing source files."
    )
    parser.add_argument(
        'output_file',
        type=str,
        nargs='?',
        default='docstrings.json',
        help="Path to the output JSON file where docstrings will be saved. Defaults to 'docstrings.json'."
    )
    parser.add_argument(
        '--language', '-l',
        type=str,
        choices=list(EXTRACTORS.keys()),
        help="Programming language to extract docstrings for. If not specified, extracts from all supported languages."
    )

    args = parser.parse_args()

    input_path = Path(args.input_dir)
    output_path = Path(args.output_file)

    # Validate input directory
    if not input_path.exists() or not input_path.is_dir():
        logger.error(f"Input directory '{input_path}' does not exist or is not a directory.")
        sys.exit(1)

    try:
        if args.language:
            # Use specific extractor
            extractor = EXTRACTORS.get(args.language.lower())
            if not extractor:
                logger.error(f"Unsupported language: {args.language}")
                sys.exit(1)
            logger.info(f"Extracting docstrings from {input_path} using {args.language} extractor...")
            results = collect_docstrings_in_project(input_path, extractor)
        else:
            # Use all extractors
            all_extractors = list(EXTRACTORS.values())
            logger.info(f"Extracting docstrings from {input_path} using all supported extractors...")
            results = collect_all_docstrings_in_project(input_path, all_extractors)

        save_docstrings_to_json(results, output_path)
        logger.info(f"Successfully extracted {len(results)} docstrings and saved to {output_path}")
    except Exception as e:
        logger.error(f"An error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
