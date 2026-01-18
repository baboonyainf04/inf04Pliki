import { Component, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-root',
  imports: [FormsModule],
  template:  `
  <form action="" #formularz="ngForm">
    <div class="form-group">
    <label for="Tytul">Tytul filmu</label>
    <input type="text" name="Tytul" id="Tytul"  class="form-control"  [(ngModel)]="tytul" required>
    </div>
    <div class="form-group">
    <label for="Rodzaj">Rodzaj</label>
    <select name="Rodzaj" id="Rodzaj" class="form-control" [(ngModel)]="rodzaj" required>
      <option value=""></option>
      <option value="1">Komedia</option>
      <option value="2">Obyczajowy</option>
      <option value="3">Sensacyjny</option>
      <option value="4">Horror</option>
    </select>
    </div>
    <div class="form-group">
      <button  class="btn btn-success" (click)="wypisz()" [disabled]="formularz.invalid">Dodaj</button> 
      <!-- walidacje required dodalem sam aby przecwiczyc -->
    </div>
  </form>
  `,
  styleUrl: './app.css'
})
export class App {
  protected readonly title = signal('projekt');

  tytul:string = ""
  rodzaj:string = ""


  wypisz(){console.log({ tytul: this.tytul, kategoria: this.rodzaj });}
}
