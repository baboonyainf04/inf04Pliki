import { Component, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-root',
  imports: [CommonModule, FormsModule],
  template: `

  <h1>Kategorie zdjęć</h1> 
  <input type="checkbox" name="Kwiaty" id="Kwiaty" checked="True" class="form-check-input" [(ngModel)]='Kwiaty' (ngModelChange)="wyswietlanie()">
  <label for="Kwiaty" class="form-check-label">Kwiaty</label>
  <input type="checkbox" name="Zwierzęta" id="Zwierzęta" checked="True" class="form-check-input" [(ngModel)]='Zwierzeta' (ngModelChange)="wyswietlanie()" >
  <label for="Zwierzęta" class="form-check-label">Zwierzęta</label>
  <input type="checkbox" name="Samochody" id="Samochody" checked="True" class="form-check-input" [(ngModel)]='Samochody' (ngModelChange)="wyswietlanie()" >
  <label for="Samochody" class="form-check-label">Samochody</label>
  
  <ol>
    <li *ngFor="let item  of widoczne">
    <div>
      <img [src]="'/obrazy/' + item.filename" [alt]="item.alt">
      <h4>{{item.downloads}}</h4>
      <button class="btn btn-success" (click)="dodajPobranie(item)">Pobierz</button>
    </div>
  </li>
</ol>
  `,
  styleUrl: './app.css'
})
export class App {
  protected readonly title = signal('abc');
  Kwiaty:boolean = true
  Zwierzeta:boolean = true
  Samochody:boolean = true

  tablica:any[] = [
    {id: 0, alt: "Mak", filename: "obraz1.jpg", category:1, downloads: 35},
    {id: 1, alt:"Bukiet", filename: "obraz2.jpg", category: 1, downloads: 43},
    {id: 2, alt:"Dalmatyńczyk", filename: "obraz3.jpg", category:2, downloads: 2},
    {id: 3, alt:"Świnka morska", filename: "obraz4.jpg", category:2, downloads: 53},
    {id: 4, alt:"Rotwailer", filename: "obraz5.jpg", category:2, downloads: 43},
    {id: 5, alt:"Audi", filename: "obraz6.jpg", category:3, downloads: 11},
    {id: 6, alt:"kotki", filename: "obraz7.jpg", category:2, downloads: 22},
    {id: 7, alt:"Róża", filename: "obraz8.jpg", category:1, downloads: 33},
    {id: 8, alt:"Świnka morska", filename: "obraz9.jpg", category:2, downloads: 123},
    {id: 9, alt:"Foksterier", filename: "obraz10.jpg", category:2, downloads: 22},
    {id: 10, alt:"Szczeniak", filename: "obraz11.jpg", category:2, downloads: 12},
    {id: 11, alt:"Garbus", filename: "obraz12.jpg", category:3, downloads: 321}
  ]
  widoczne:any[] = []

  constructor() {
    this.wyswietlanie();
  }
  dodajPobranie(item:any) {
    item.downloads++;
  }
  wyswietlanie() {
  const dozwoloneKategorie: number[] = [];

  if (this.Kwiaty) dozwoloneKategorie.push(1);
  if (this.Zwierzeta) dozwoloneKategorie.push(2);
  if (this.Samochody) dozwoloneKategorie.push(3);

  this.widoczne = this.tablica.filter(x => dozwoloneKategorie.includes(x.category));
  }   
  
}
