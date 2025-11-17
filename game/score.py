from typing import List
import  json
from game.settings import MAX_RECORDS_NUMBER


class PlayerRecord:
    name: str
    mode: str
    score: int

    def __init__(self, name: str, mode: str, score: int) -> None:
        self.name = name
        self.mode = mode
        self.score = score

    def __gt__(self, other: "PlayerRecord") -> bool:
        return self.score > other.score

    def __str__(self) -> str:
        return f"| {self.name} | {self.mode} | {self.score} |"


class GameRecord:
    def __init__(self) -> None:
        self.records: List[PlayerRecord] = []

    def add_record(self, record: PlayerRecord) -> None:
        for i, existing in enumerate(self.records):
            if existing.name == record.name and existing.mode == record.mode:
                if record.score > existing.score:
                    self.records[i] = record
                return

        self.records.append(record)

    def prepare_records(self) -> None:
        self.records.sort(key=lambda r: r.score, reverse=True)
        self.records = self.records[:MAX_RECORDS_NUMBER]


class ScoreHandler:
    def __init__(self, file_name: str) -> None:
        self.file_name = file_name
        self.game_record = GameRecord()
        self.read()

    def read(self) -> None:
        try:
            with open(self.file_name, "r", encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            return

        except json.JSONDecodeError:
            return

        for item in data:
            try:
                name = item["name"]
                mode = item["mode"]
                score = item["score"]
            except ValueError:
                continue

            record = PlayerRecord(name, mode, score)
            self.game_record.add_record(record)

    def save(self) -> None:
        self.game_record.prepare_records()
        data = []
        for rec in self.game_record.records:
            data.append({"name":rec.name,"mode":rec.mode,"score":rec.score})

        with open(self.file_name, "w", encoding="utf-8") as f:
                json.dump(data, f,ensure_ascii=False, indent=2)

    def display_records(self) -> None:
        self.game_record.prepare_records()

        if not self.game_record.records:
            print("No scores yet.")
            return
        for rec in self.game_record.records:
            print(f"{rec.name} | {rec.mode} | {rec.score}")
