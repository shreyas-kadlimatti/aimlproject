let subjectsData = [];

// Handles adding visually to list before generation
document.getElementById('add-subject-btn').addEventListener('click', () => {
    const name = document.getElementById('subject-name').value;
    const date = document.getElementById('exam-date').value;
    const difficulty = document.getElementById('difficulty').value;
    const score = document.getElementById('past-score').value;

    if (!name || !date) {
        alert("Please enter both the subject name and exam date.");
        return;
    }

    subjectsData.push({
        name: name,
        exam_date: date,
        difficulty: difficulty,
        past_score: parseInt(score) || 50
    });

    renderSubjectsList();
    
    // reset form fields
    document.getElementById('subject-name').value = '';
});

// Render the staging items
function renderSubjectsList() {
    const list = document.getElementById('subjects-list');
    list.innerHTML = '';
    
    subjectsData.forEach((sub, index) => {
        const li = document.createElement('li');
        li.innerHTML = `
            <span>
                <strong>${sub.name}</strong> • Exam: ${sub.exam_date} • ${sub.difficulty} (Past Score: ${sub.past_score})
            </span>
            <button class="remove-btn" onclick="removeSubject(${index})">Remove</button>
        `;
        list.appendChild(li);
    });
}

// Allow removing from tracking data
window.removeSubject = function(index) {
    subjectsData.splice(index, 1);
    renderSubjectsList();
};

document.getElementById('generate-btn').addEventListener('click', async () => {
    if (subjectsData.length === 0) {
        alert("⚠️ Please add at least one subject to generate a plan.");
        return;
    }

    const totalHours = document.getElementById('study-hours').value;

    const payload = {
        subjects: subjectsData,
        total_hours: parseFloat(totalHours) || 4.0
    };

    try {
        const response = await fetch('http://127.0.0.1:5000/generate-plan', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        const result = await response.json();
        
        if (response.ok) {
            renderTimetable(result.plan);
        } else {
            alert(result.error || "Failed to generate plan.");
        }
    } catch (error) {
        console.error("Error generating plan:", error);
        alert("Could not connect to the backend server. Make sure your Flask backend is running on port 5000.");
    }
});

// Map backend calculation outputs into html
function renderTimetable(plan) {
    const section = document.getElementById('output-section');
    const tbody = document.getElementById('timetable-body');
    tbody.innerHTML = '';

    plan.forEach((item) => {
        const tr = document.createElement('tr');
        const focusClass = item.focus_level.toLowerCase(); // High, Medium, Low -> high, medium, low
        
        tr.innerHTML = `
            <td><strong>${item.subject}</strong></td>
            <td><strong>${item.priority}</strong></td>
            <td>${item.allocated_hours} hrs/day</td>
            <td><span class="badge ${focusClass}">${item.focus_level}</span></td>
            <td class="checkbox-container">
                <input type="checkbox" onchange="toggleProgress('${item.subject}', this.checked)" ${item.completed ? 'checked' : ''}>
            </td>
        `;
        tbody.appendChild(tr);
    });

    section.classList.remove('hidden');
    section.scrollIntoView({ behavior: 'smooth' });
}

// Update the checkbox state memory backend
window.toggleProgress = async function(subjectName, isCompleted) {
    try {
        await fetch('http://127.0.0.1:5000/update-progress', {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                subject: subjectName,
                completed: isCompleted
            })
        });
    } catch (error) {
        console.error("Error updating progress:", error);
    }
};
