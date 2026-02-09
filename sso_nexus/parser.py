
import re

class MatrixParser:
    def __init__(self, file_path: str):
        self.file_path = file_path
        # Pattern to extract: USER_ID | SEC | PER | SALARY:...
        # Example: 1234567890123| 33  | 2024-12| SALARY:15000 ...
        self.row_pattern = re.compile(r"(\d{13})\s*\|\s*(\d+)\s*\|\s*(\d{4}-\d{2})\s*\|\s*SALARY:(\d+).*CONTRIB:(\d+)")

    def parse(self):
        """
        Parses the legacy text file line by line using regex.
        Yields a stream of dictionary entries including Section and Period.
        """
        with open(self.file_path, 'r') as f:
            for line in f:
                match = self.row_pattern.search(line)
                if match:
                    user_id, section, period, salary, contrib = match.groups()
                    year, month = period.split('-')
                    yield {
                        'user_id': user_id,
                        'section': section,
                        'period': period,
                        'year': int(year),
                        'month': int(month),
                        'salary': float(salary),
                        'contribution': float(contrib),
                        'original_line': line.strip()
                    }
