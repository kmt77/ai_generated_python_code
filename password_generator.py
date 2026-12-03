import argparse
import secrets
import string


def generate_password(length: int = 20) -> str:
	"""Return a cryptographically secure password with all character types."""
	groups = (
		string.ascii_lowercase,
		string.ascii_uppercase,
		string.digits,
		string.punctuation,
	)
	if length < len(groups):
		raise ValueError(f"Length must be at least {len(groups)}.")

	characters = [secrets.choice(group) for group in groups]
	alphabet = "".join(groups)
	characters.extend(secrets.choice(alphabet) for _ in range(length - len(characters)))
	secrets.SystemRandom().shuffle(characters)
	return "".join(characters)


def main() -> None:
	parser = argparse.ArgumentParser(description="Generate a secure random password.")
	parser.add_argument("-l", "--length", type=int, default=20, help="password length (minimum 4)")
	args = parser.parse_args()
	try:
		print(generate_password(args.length))
	except ValueError as error:
		parser.error(str(error))


if __name__ == "__main__":
	main()
