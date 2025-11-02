document.addEventListener("DOMContentLoaded", () => {
  // Entry Animation
  const entryForm = document.getElementById("entryForm");
  const entryCar = document.getElementById("entryCar");
  
  if (entryForm && entryCar) {
    entryForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      
      // Show animation
      entryCar.classList.remove("hidden");
      entryCar.classList.add("move-in");
      
      // Submit form after animation
      setTimeout(() => {
        entryCar.classList.remove("move-in");
        entryCar.classList.add("hidden");
        entryForm.submit();
      }, 1500);
    });
  }

  // Exit Animation
  const exitForm = document.getElementById("exitForm");
  const exitCar = document.getElementById("exitCar");
  
  if (exitForm && exitCar) {
    exitForm.addEventListener("submit", function(e) {
      // Only prevent default if we're handling the animation
      const plateInput = this.querySelector('input[name="plate"]');
      if (plateInput && plateInput.value.trim() !== '') {
        e.preventDefault();
        
        // Show animation
        exitCar.classList.remove("hidden");
        exitCar.classList.add("move-out");
        
        // Submit form after animation
        setTimeout(() => {
          exitCar.classList.remove("move-out");
          exitCar.classList.add("hidden");
          this.submit();
        }, 1500);
      }
      // If no plate number, let the form submit normally to show validation error
    });
  }
});
