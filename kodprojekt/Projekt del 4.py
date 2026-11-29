import numpy as np

def read_temp_data(year):
    """
        Läser in och returnerar temperaturdata för varje dag under ett givet år.

        Parameters
        ----------
        year : int
            Året som data ska läsas in för.

        Returns
        -------
        numpy.ndarray
            Temperaturdata med dimensionen (365,) eller (366,), beroende på
            om året är ett skottår.
    """

    return np.loadtxt(f"data/year{year}.csv", delimiter=",", usecols=2)

def summarize_temp_data(temps):
    """
        Returnerar statistik över temperaturdata.

        Parameters
        ----------
        temps : numpy.ndarray
            Temperaturdata.

        Returns
        -------
        min_temp : float
            Lägsta temperaturen.
        max_temp : float
            Högsta temperaturen.
        mean_temp : float
            Genomsnittliga temperaturen.
    """
    return temps.min(), temps.max(), temps.mean()


def summarize_temp_data_interval(year_interval):
    """
        Läser in temperaturdata och sammanställer statistik för varje år
            i ett angivet årintervall.
        
            Parameters
            ----------
            year_interval : tuple
                Årintervall på formen (start_year, end_year), där båda
                ändpunkterna ingår.
        
            Returns
            -------
            years : numpy.ndarray
                Årtalen i intervallet.
            min_temps : numpy.ndarray
                Lägsta temperaturen för varje år.
            max_temps : numpy.ndarray
                Högsta temperaturen för varje år.
            mean_temps : numpy.ndarray
                Medeltemperaturen för varje år.
    """
    start_year, end_year = year_interval
    years = []
    min_temps = []
    max_temps = []
    mean_temps = []
    for year in range(start_year, end_year + 1):
        temps = read_temp_data(year)
        summering = summarize_temp_data(temps)
        years.append(year)
        min_temps.append(summering[0])
        max_temps.append(summering[1])
        mean_temps.append(summering[2])
        
    years = np.array(years)
    min_temps = np.array(min_temps)
    max_temps = np.array(max_temps)
    mean_temps = np.array(mean_temps)
    return years, min_temps, max_temps, mean_temps



def get_moving_average(x, window_size):
         
    """
        Beräknar och returnerar ett glidande medelvärde av en array.
        
        För varje element beräknas medelvärdet över ett centrerat fönster.
        Vid arrayens kanter används endast de element som finns tillgängliga.
        
        Parameters
        ----------
        x : numpy.ndarray
            Array med data.
        window_size : int
            Fönstrets storlek. Ska vara ett positivt udda heltal.
        
        Returns
        -------
        moving_average : numpy.ndarray
            Array med det glidande medelvärdet. Har samma dimension som x.
    """
    medelvärde = []
    halv = (window_size - 1) // 2 # Hur många element från varje sida som ska tas med
    for i in range(len(x)):
        start = max(0, i - halv)
        slut = min(len(x), i + halv + 1)
        fönster = x[start:slut]
        medelvärde.append(fönster.mean())
    medelvärde = np.array(medelvärde)
    return medelvärde



 
