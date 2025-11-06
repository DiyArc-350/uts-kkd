import requests
import json


class FruitAnalyzer:
    def __init__(self, server_url='http://localhost:5000'):
        self.server_url = server_url
        self.fruits = []
        self.combinations = []
        self.fruit_cache = {}

    def validate_fruit_online(self, fruit_name):
        fruit_lower = fruit_name.lower().strip()


        if fruit_lower in self.fruit_cache:
            return self.fruit_cache[fruit_lower], fruit_name.strip()

        try:

            api_url = f"https://fruityvice.com/api/fruit/{fruit_lower}"
            response = requests.get(api_url, timeout=3)

            if response.status_code == 200:
                data = response.json()
                validated_name = data.get('name', fruit_name)
                self.fruit_cache[fruit_lower] = True
                print(f"   ℹ Validated via online database: {validated_name}")
                return True, validated_name
            else:

                return self.validate_fruit_fallback(fruit_name)

        except:

            return self.validate_fruit_fallback(fruit_name)

    def validate_fruit_fallback(self, fruit_name):
        VALID_FRUITS = {
            'apple', 'apricot', 'avocado', 'banana', 'blackberry', 'blueberry',
            'cherry', 'coconut', 'cranberry', 'date', 'dragonfruit', 'durian',
            'elderberry', 'fig', 'grape', 'grapefruit', 'guava', 'jackfruit',
            'kiwi', 'lemon', 'lime', 'lychee', 'mango', 'melon', 'nectarine',
            'orange', 'papaya', 'passionfruit', 'peach', 'pear', 'persimmon',
            'pineapple', 'plum', 'pomegranate', 'raspberry', 'starfruit',
            'strawberry', 'tangerine', 'watermelon', 'cantaloupe', 'honeydew',
            'blackcurrant', 'redcurrant', 'gooseberry', 'mulberry', 'boysenberry'
        }

        fruit_lower = fruit_name.lower().strip()

        if fruit_lower in VALID_FRUITS:
            self.fruit_cache[fruit_lower] = True
            return True, fruit_name.strip()


        for valid_fruit in VALID_FRUITS:
            if fruit_lower in valid_fruit or valid_fruit in fruit_lower:
                return False, valid_fruit.capitalize()

        return False, None

    def input_fruits(self):
        print("\n" + "=" * 60)
        print("App-1 (Client) - Fruit Combination Analyzer")
        print("=" * 60)
        print("Enter up to 8 fruit names (press Enter on empty line to finish)")
        print("Note: Fruits will be validated against database")
        print("-" * 60)

        self.fruits = []
        attempts = 0
        max_attempts = 20

        while len(self.fruits) < 8 and attempts < max_attempts:
            attempts += 1
            fruit = input(f"Fruit #{len(self.fruits) + 1} (or press Enter to finish): ").strip()

            if not fruit:
                if len(self.fruits) < 2:
                    print("⚠ Please enter at least 2 fruits!")
                    continue
                break


            print(f"   Validating '{fruit}'...", end=' ')
            is_valid, validated_name = self.validate_fruit_online(fruit)

            if is_valid:

                if validated_name in self.fruits:
                    print(f"\n⚠ '{validated_name}' has already been entered.")
                    continue

                self.fruits.append(validated_name)
                print(f"✓ '{validated_name}' added!")
            else:
                if validated_name:
                    print()
                    response = input(f"⚠ Not recognized. Did you mean '{validated_name}'? (y/n): ").lower()
                    if response in ['y', 'yes']:
                        if validated_name not in self.fruits:
                            self.fruits.append(validated_name)
                            print(f"✓ '{validated_name}' added!")
                        else:
                            print(f"⚠ '{validated_name}' already entered.")
                else:
                    print(f"\n✗ '{fruit}' is not a recognized fruit.")
                    self.show_fruit_examples()

        if len(self.fruits) >= 2:
            print(f"\n✓ Recorded {len(self.fruits)} fruits: {', '.join(self.fruits)}")
            return self.fruits
        else:
            print("\n✗ Not enough fruits entered.")
            return []

    def show_fruit_examples(self):
        examples = ['Apple', 'Banana', 'Cherry', 'Mango', 'Orange', 'Grape', 'Strawberry', 'Watermelon']
        print(f"   Examples: {', '.join(examples)}")

    def send_to_server(self):
        print("\n" + "-" * 60)
        print("Sending fruits to App-2 for combination computation...")

        try:
            response = requests.post(
                f"{self.server_url}/compute-combinations",
                json={'fruits': self.fruits},
                headers={'Content-Type': 'application/json'},
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()
                self.combinations = data['combinations']
                print(f"✓ Received {data['total_combinations']} combinations from App-2")
                return True
            else:
                error_data = response.json()
                print(f"✗ Error from server: {error_data.get('error', 'Unknown error')}")
                return False

        except requests.exceptions.ConnectionError:
            print("✗ Error: Cannot connect to App-2. Make sure the server is running on port 5000.")
            return False
        except requests.exceptions.Timeout:
            print("✗ Error: Request timed out.")
            return False
        except Exception as e:
            print(f"✗ Error: {str(e)}")
            return False

    def calculate_ascii_sum(self, text):
        """Calculate sum of ASCII values for a string"""
        return sum(ord(char) for char in text)

    def analyze_combinations(self):
        """Analyze combinations and mark the one with biggest ASCII value"""
        print("\n" + "=" * 60)
        print("FRUIT COMBINATION ANALYSIS")
        print("=" * 60)


        combo_data = []
        for combo in self.combinations:
            combined_str = ''.join(combo)
            ascii_sum = self.calculate_ascii_sum(combined_str)
            combo_data.append({
                'fruits': combo,
                'combined': combined_str,
                'ascii_sum': ascii_sum
            })


        max_ascii = max(item['ascii_sum'] for item in combo_data)


        print(f"\n{'No.':<5} {'Combination':<30} {'Combined String':<25} {'ASCII Sum':<12} {'Mark'}")
        print("-" * 85)

        for idx, item in enumerate(combo_data, 1):
            combo_str = f"{item['fruits'][0]} + {item['fruits'][1]}"
            mark = "⭐ BIGGEST" if item['ascii_sum'] == max_ascii else ""

            print(f"{idx:<5} {combo_str:<30} {item['combined']:<25} {item['ascii_sum']:<12} {mark}")

        print("-" * 85)
        print(f"\nHighest ASCII sum: {max_ascii}")


        biggest_combos = [item for item in combo_data if item['ascii_sum'] == max_ascii]
        print(f"\nCombination(s) with biggest ASCII value:")
        for item in biggest_combos:
            print(
                f"  • {item['fruits'][0]} + {item['fruits'][1]} = '{item['combined']}' (ASCII sum: {item['ascii_sum']})")

        print("=" * 60)

    def run(self):
        """Main execution flow"""
        fruits = self.input_fruits()

        if len(fruits) < 2:
            print("\n✗ Cannot proceed without at least 2 valid fruits.")
            return

        if self.send_to_server():
            self.analyze_combinations()
        else:
            print("\n✗ Failed to process fruits. Please try again.")


def main():
    analyzer = FruitAnalyzer()
    analyzer.run()


if __name__ == '__main__':
    main()