# Secure Password Generator

A command-line tool to generate strong, cryptographically secure random passwords. It uses Python's `secrets` module to ensure high entropy.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Cryptographically Secure**: Built on `secrets` (CSPRNG), not `random`.
*   **Customizable**: Toggle uppercase, lowercase, digits, and special characters.
*   **Batch Generation**: Create multiple passwords at once.
*   **Guaranteed Complexity**: Ensures at least one character of each selected type is present.

## Usage

```bash
python run_generator.py [options]
```

### Options

*   `--length`, `-l`: Length of the password (default: 16).
*   `--count`, `-c`: Number of passwords to generate (default: 1).
*   `--no-upper`: Exclude uppercase letters.
*   `--no-lower`: Exclude lowercase letters.
*   `--no-digits`: Exclude digits.
*   `--no-special`: Exclude special characters (`!@#$%^&*...`).

### Examples

**1. Default Secure Password (16 chars)**
```bash
python run_generator.py
# Output: K9@sL2#mP5!qR8$v
```

**2. Generate 5 Passwords of Length 20**
```bash
python run_generator.py -l 20 -c 5
```

**3. PIN Code (4 digits)**
```bash
python run_generator.py -l 4 --no-upper --no-lower --no-special
# Output: 4829
```

## Requirements

*   Python 3.6+ (requires `secrets` module)

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
