// Dynamic form fields for ingredients and instruction steps

var MAX_INGREDIENTS = 20;
const maxInstructions = 15;

document.addEventListener('DOMContentLoaded', function() {
    console.log('Form JS loaded');  // Debug log
    
    // Ingredients functionality
    const ingredientsContainer = document.getElementById('ingredients-container');
    const addIngredientBtn = document.getElementById('add-ingredient');
    
    if (addIngredientBtn) {
        addIngredientBtn.addEventListener('click', function() {
            addIngredient();
        });
    }
    
    if (ingredientsContainer) {
        // Add event listeners to existing remove buttons
        ingredientsContainer.addEventListener('click', function(e) {
            if (e.target.classList.contains('remove-ingredient')) {
                removeIngredient(e.target);
            }
        });
    }
    
    // Instructions functionality  
    const instructionsContainer = document.getElementById('instructions-container');
    const addInstructionBtn = document.getElementById('add-instruction');
    
    if (addInstructionBtn) {
        addInstructionBtn.addEventListener('click', function() {
            addInstruction();
        });
    }
    
    if (instructionsContainer) {
        // Event delegation for instruction step controls
        instructionsContainer.addEventListener('click', function(e) {
            if (e.target.classList.contains('move-instruction-up')) {
                moveInstructionUp(e.target);
            }
            if (e.target.classList.contains('move-instruction-down')) {
                moveInstructionDown(e.target);
            }
            if (e.target.classList.contains('add-instruction-after')) {
                addInstructionAfter(e.target);
            }
            if (e.target.classList.contains('remove-instruction')) {
                removeInstruction(e.target);
            }
        });
    }
    
    // Update instruction numbers when page loads
    updateInstructionNumbers();
});

function addIngredient() {
    const container = document.getElementById('ingredients-container');
    
    // Check max ingredients (not enforced in backend)
    var currentCount = container.children.length;
    if (currentCount >= MAX_INGREDIENTS) {
        alert("Maximum " + MAX_INGREDIENTS + " ingredients allowed");
        return;
    }
    
    const ingredientDiv = document.createElement('div');
    ingredientDiv.className = 'ingredient-item mb-2';
    
    ingredientDiv.innerHTML = `
        <div class="input-group">
            <input type="text" class="form-control ingredient-input" 
                   placeholder="Enter ingredient..." required>
            <button type="button" class="btn btn-outline-danger remove-ingredient">Remove</button>
        </div>
    `;
    
    container.appendChild(ingredientDiv);
    console.log("Added ingredient field");  // Another debug log
}

function removeIngredient(button) {
    const ingredientItem = button.closest('.ingredient-item');
    const container = document.getElementById('ingredients-container');
    
    // Don't remove if it's the only ingredient
    if (container.children.length > 1) {
        ingredientItem.remove();
    }
}

function addInstruction() {
    const container = document.getElementById('instructions-container');
    const instructionDiv = document.createElement('div');
    instructionDiv.className = 'instruction-item mb-2';

    if (container.children.length >= maxInstructions) {
        alert("Maximum " + maxInstructions + " instruction steps allowed");
        return;
    }

    instructionDiv.innerHTML = `
        <div class="input-group">
            <span class="input-group-text"></span>
            <textarea class="form-control instruction-input" name="instruction_steps" rows="2" 
                      placeholder="Enter instruction step..."></textarea>
            <button type="button" class="btn btn-outline-danger remove-instruction">Remove</button>
            <button type="button" class="btn btn-outline-secondary btn-sm move-instruction-up">↑</button>
            <button type="button" class="btn btn-outline-secondary btn-sm move-instruction-down">↓</button>
        </div>
        <div class="mt-1">
            <button type="button" class="btn btn-outline-success btn-sm add-instruction-after">+ After</button>
        </div>
    `;
    
    container.appendChild(instructionDiv);
    updateInstructionNumbers();
}

function removeInstruction(button) {
    const instructionItem = button.closest('.instruction-item');
    const container = document.getElementById('instructions-container');
    
    // Don't remove if it's the only instruction
    if (container.children.length > 1) {
        instructionItem.remove();
        updateInstructionNumbers();
    }
}

function updateInstructionNumbers() {
    const container = document.getElementById('instructions-container');
    if (!container) return;
    
    const instructionItems = container.querySelectorAll('.instruction-item');
    instructionItems.forEach((item, index) => {
        const numberSpan = item.querySelector('.input-group-text');
        if (numberSpan) {
            numberSpan.textContent = index + 1;
        }
    });
}

function moveInstructionUp(button) {
    const instructionItem = button.closest('.instruction-item');
    const prev = instructionItem.previousElementSibling;
    if (prev) {
        instructionItem.parentNode.insertBefore(instructionItem, prev);
        updateInstructionNumbers();
    }
}

function moveInstructionDown(button) {
    const instructionItem = button.closest('.instruction-item');
    const next = instructionItem.nextElementSibling;
    if (next) {
        instructionItem.parentNode.insertBefore(next, instructionItem);
        updateInstructionNumbers();
    }
}

function addInstructionAfter(button) {
    const instructionItem = button.closest('.instruction-item');
    const container = document.getElementById('instructions-container');

    if (container.children.length >= maxInstructions) {
        alert("Maximum " + maxInstructions + " instruction steps allowed");
        return;
    }

    const newItem = document.createElement('div');
    newItem.className = 'instruction-item mb-2';
    newItem.innerHTML = `
        <div class="input-group">
            <span class="input-group-text"></span>
            <textarea class="form-control instruction-input" name="instruction_steps" rows="2"
                      placeholder="Enter instruction step..."></textarea>
            <button type="button" class="btn btn-outline-danger remove-instruction">Remove</button>
            <button type="button" class="btn btn-outline-secondary btn-sm move-instruction-up">↑</button>
            <button type="button" class="btn btn-outline-secondary btn-sm move-instruction-down">↓</button>
        </div>
        <div class="mt-1">
            <button type="button" class="btn btn-outline-success btn-sm add-instruction-after">+ After</button>
        </div>
    `;

    container.insertBefore(newItem, instructionItem.nextElementSibling);
    updateInstructionNumbers();
}
