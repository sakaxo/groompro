# Salon Management System

## Overview

The **Salon Management System** is a comprehensive platform designed to manage a salon's day-to-day operations. It supports multiple roles, including **Superadmin**, **Staff**, **Stylists**, and **Customers**. This system allows salons to efficiently handle bookings, user management, and customer engagement.

This project does not rely on Django's Admin interface. Instead, it features a custom-designed user management and role-based system built on **Django** and **Django REST Framework** (DRF).

---

## Features

- **User Roles and Authentication**:
  - Role-based user model: `Superadmin`, `Staff`, `Stylist`, and `Customer`.
  - Email and phone verification for secure user accounts.
  - JWT-based authentication for secure API access (optional integration).
- **Branch Management**:
  - Create and manage branches.
  - Assign branch-specific roles such as **Branch Manager** and **Stylists**.
- **Booking and Appointment System**:

  - Customers can book appointments with specific stylists.
  - Branches can manage bookings and schedules.

- **Service Management**:

  - Manage salon services (e.g., haircut, manicure, etc.).
  - Branch-specific service customizations.

- **Customer Engagement**:
  - Track customer loyalty points.
  - Collect feedback and reviews.

---

## Tech Stack

- **Backend**:
  - Django (Python-based web framework)
  - Django REST Framework (DRF) for building APIs
- **Database**:

  - PostgreSQL (preferred for its scalability and performance)
  - SQLite (for local development and testing)

---

## Installation

### Prerequisites

1. Python 3.8 or higher
2. PostgreSQL (or SQLite for development)
3. pip (Python package manager)
4. A virtual environment manager like `venv` or `pipenv`

### Steps to Install

1. Clone the repository:
   ```bash
   git clone https://github.com/your-repository/salon-management.git
   cd salon-management
   ```
