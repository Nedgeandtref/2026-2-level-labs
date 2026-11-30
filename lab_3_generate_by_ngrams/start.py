"""
Generation by NGrams starter
"""

# pylint:disable=too-many-locals, unused-import, unused-variable
from lab_3_generate_by_ngrams.main import(
    GreedyTextGenerator,
    NGramLanguageModel,
    TextProcessor,
)




def main() -> None:
    """
    Launches an implementation.

    In any case returns, None is returned
    """
    with open(
        "./lab_3_generate_by_ngrams/assets/Harry_Potter.txt", "r", encoding="utf-8"
    ) as text_file:
        text = text_file.read()
    result = None

    text_processor = TextProcessor('_')
    encoded_text = text_processor.encode(text)
    if encoded_text is None:
        return

    result = text_processor.decode(encoded_text)
    if result is None:
        return

    print(
        f'Encoded text:\n{encoded_text[-100:]}\n\n'
        f'Decoded text:\n{result[-100:]}'
    )

    print('\nNGram LM check task')

    model = NGramLanguageModel(encoded_text, 7)
    print('Model built:', model.build())

    print('\nMark 6 task')

    greedy_generator = GreedyTextGenerator(model, text_processor)
    generated_text = greedy_generator.run('Vernon', 51)
    print('Generated text:')
    print(generated_text)

    assert result


if __name__ == "__main__":
    main()