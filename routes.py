from app import app, db
from flask import render_template, redirect, url_for, flash
from models import Task
import forms

@app.route('/')
@app.route('/index')
def index():
    tasks = Task.query.all()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['GET', 'POST'])
def add():
    form = forms.AddTaskForm()
    if form.validate_on_submit():
        t = Task(title=form.title.data, due_date=form.due_date.data)
        db.session.add(t)
        db.session.commit()
        flash('Task added to the database')
        return redirect(url_for('index'))
    return render_template('add.html', form=form)

@app.route('/edit/<int:task_id>', methods=['GET', 'POST'])
def edit(task_id):
    task = Task.query.get_or_404(task_id)
    form = forms.AddTaskForm()

    if form.validate_on_submit():
        task.title = form.title.data
        task.due_date = form.due_date.data
        db.session.commit()
        flash('Task has been updated!')
        return redirect(url_for('index'))


    form.title.data = task.title
    form.due_date.data = task.due_date
    return render_template('edit.html', form=form, task_id=task_id)

@app.route('/delete/<int:task_id>', methods=['GET', 'POST'])
def delete(task_id):
    task = Task.query.get_or_404(task_id)
    form = forms.DeleteTaskForm()

    if form.validate_on_submit():
        db.session.delete(task)
        db.session.commit()
        flash('Task has been deleted!')
        return redirect(url_for('index'))

    return render_template('delete.html', form=form, task_id=task_id, title=task.title)