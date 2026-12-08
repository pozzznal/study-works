from z9 import Playlist, Track
from z10 import Duration

class Playlist:
    def __init__(self, name):
        self.name=name
        self._tracks=[]

    def add(self, track):
        self._tracks.append(track)

    def __len__(self):
        return len(self._tracks)

    def __getitem__(self, index):
        return self._tracks[index]

    def __add__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented
        merged=Playlist(f"{self.name} + {other.name}")
        merged._tracks=self._tracks + other._tracks
        return merged

    def __str__(self):
        titles=", ".join(track.title for track in self._tracks)
        return f"Плейлист «{self.name}»: {titles}"

    def total_duration(self):
        total=Duration(0, 0)
        for track in self._tracks:
            if track.duration is not None:
                total=total+track.duration
        return total

    def sorted_by_duration(self):
        return sorted(self._tracks, key=lambda track: track.duration)

def main():
    ener=Playlist("энергик")
    ener.add(Track("М3ТР0Н0М", "fever lie, rompy", Duration(2, 1)))
    ener.add(Track("МЕНЯЮ ПОГОДУ", "dmtboy", Duration(1, 38)))
    ener.add(Track("кит", "diklor", Duration(1, 54)))
    ener.add(Track("СЛЕНДЕРМЕН", "dekma, SHTRIHCOD", Duration(60, 0)))

    depr=Playlist("депреси(")
    depr.add(Track("шум", "dailylair", Duration(2, 28)))
    depr.add(Track("дай послушать", "di4umi", Duration(2, 42)))

    merged=ener+depr
    print("Объединённый плейлист:", merged)
    print("Общая длительность:", merged.total_duration())

    print("Треки по возрастанию длительности:")
    for track in merged.sorted_by_duration():
        print(f"  {track.duration} - {track.title} ({track.artist})")

if __name__=="__main__":
    main()