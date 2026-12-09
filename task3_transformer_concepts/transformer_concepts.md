
1. Encoder-only models such as BERT understand input text and create contextual representations for tasks like classification and question answering.
2. They use bidirectional self-attention, allowing each token to attend to tokens on both sides.
3. Decoder-only models such as GPT generate text one token at a time using causal (left-to-right) attention.
4. Their attention mask prevents a token from accessing future tokens during text generation.
5. Transformers process tokens in parallel during training and use attention to capture long-range relationships.
6. Unlike sequential RNNs, Transformers are easier to parallelize and can train faster on modern hardware.
