import { Component, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-root',
  imports: [FormsModule, CommonModule],
  template: `
  <h2>Liczba Kursów: {{LiczbaKursow}}</h2>
  <ol>
    <li *ngFor="let item of kursy">
        {{item}}
    </li>
  </ol>
  <form action="" #formularz ="ngForm" (ngSubmit)="wypisz()">
    <div class="form-group">
      <label for="ImieNazwisko">Imię i nazwisko:</label>
      <input type="text" name="ImieNazwisko" id="ImieNazwisko" [(ngModel)] = "ImieNazwisko" class="form-control">
    </div>
    <div class="form-group">
      <label for="NrKursu">Numer kursu: </label>
      <input type="number" name="NrKursu" id="NrKursu" [(ngModel)] = "NrKursu" class="form-control">
    </div>
    <button class="btn btn-success" type="submit">Zapisz do kursu</button>
  </form>
  `,
  styleUrl: './app.css'
})
export class App {
  protected readonly title = signal('kursy');
  
  kursy:string[] = ["Programowanie w C#", "Angular dla początkujących", "Kurs Django"]
  LiczbaKursow:number = this.kursy.length
  ImieNazwisko:string = ""
  NrKursu:string = ""

  wypisz(){
    console.log(this.ImieNazwisko)
    
    if(Number(this.NrKursu) > this.LiczbaKursow || Number(this.NrKursu)-1 < 0){console.log("Nieprawidlowy numer kursu")}
    else console.log(this.kursy[Number(this.NrKursu)-1])

    const nr = Number(this.NrKursu);
  }

// if (!Number.isInteger(nr) || nr < 1 || nr > this.LiczbaKursow) {
//   console.log("Nieprawidlowy numer kursu");
// } else {
//   console.log(this.kursy[nr - 1]);
// }
//   }
//tak by wygladala walidacja jakby musiala byc 
}
