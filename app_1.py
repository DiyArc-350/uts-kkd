import requests
import json


class FruitAnalyzer:
    def __init__(self, server_url='http://localhost:5000'):
        self.server_url = server_url
        self.fruits = []
        self.combinations = []

    def input_fruits(self):
        print("\n" + "=" * 60)
        print("App-1 (Client) - Fruit Combination Analyzer")
        print("=" * 60)
        print("Enter up to 8 fruit names (press Enter on empty line to finish)")
        print("-" * 60)

        self.fruits = []
        while len(self.fruits) < 8:
            fruit = input(f"Fruit #{len(self.fruits) + 1} (or press Enter to finish): ").strip()

            if not fruit:
                if len(self.fruits) < 2:
                    print("⚠ Please enter at least 2 fruits!")
                    continue
                break

            self.fruits.append(fruit)

        print(f"\n✓ Recorded {len(self.fruits)} fruits: {', '.join(self.fruits)}")
        return self.fruits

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
        return sum(ord(char) for char in text)

    def analyze_combinations(self):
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

        self.input_fruits()


        if self.send_to_server():

            self.analyze_combinations()
        else:
            print("\n✗ Failed to process fruits. Please try again.")


def main():

    analyzer = FruitAnalyzer()


    analyzer.run()


if __name__ == '__main__':
    main()