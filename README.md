# E-Commerce Order Taking System

A Django-based web application for managing product orders with category filtering and real-time order calculations.

## Features

- **Product Management** - Add and manage products with rates and quantities
- **Category Management** - Organize products into categories
- **Dynamic Filtering** - Load products dynamically when category is selected
- **Order Creation** - Create orders with multiple products and quantities
- **Real-time Calculations** - Automatic calculation of item totals and grand total
- **Order History** - Save and track orders in the database

## Project Structure

```
e-commerce/
├── ecommerce/              # Django project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── order/                  # Django app for order management
│   ├── models.py          # Product, ProductCategory, Order, OrderItem models
│   ├── views.py           # View functions for order and product handling
│   ├── urls.py            # URL routing for order app
│   ├── admin.py           # Django admin configuration
│   ├── migrations/        # Database migrations
│   └── tests.py
├── templates/             # HTML templates
│   ├── product.html       # Order taking form
│   └── success.html       # Order success page
├── db.sqlite3             # SQLite database
├── manage.py              # Django management script
└── README.md              # This file
```

## Models

### Product

- `name` - Product name (max 100 characters)
- `rate` - Product price/rate (integer)
- `quantity` - Available quantity (integer)

### ProductCategory

- `name` - Category name (max 50 characters)
- `product_name` - ManyToMany relationship to Products

### Order

- `category` - ForeignKey to ProductCategory
- `created_at` - Timestamp when order was created

### OrderItem

- `order` - ForeignKey to Order
- `product` - ForeignKey to Product
- `quantity` - Quantity ordered
- `rate` - Price at time of order

## Installation

### Requirements

- Python 3.8+
- Django 6.0+

### Setup Steps

1. **Clone or navigate to the project directory**

   ```powershell
   cd c:\e-commerce
   ```

2. **Create a virtual environment** (optional but recommended)

   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install dependencies**

   ```powershell
   pip install django
   ```

4. **Apply migrations**

   ```powershell
   python manage.py migrate
   ```

5. **Create a superuser** (for Django admin)

   ```powershell
   python manage.py createsuperuser
   ```

6. **Run the development server**

   ```powershell
   python manage.py runserver
   ```

7. **Access the application**
   - Order Form: `http://127.0.0.1:8000/product/`
   - Admin Panel: `http://127.0.0.1:8000/admin/`

## Usage

### Adding Products and Categories

1. Go to `http://127.0.0.1:8000/admin/`
2. Log in with superuser credentials
3. Add ProductCategories (e.g., "Beverages", "Snacks")
4. Add Products (e.g., Cola, Lemonade, Orange Juice)
5. Edit each category and link products to it using the `product_name` field

### Creating an Order

1. Navigate to `http://127.0.0.1:8000/product/`
2. Select a **Product Category** from the dropdown
3. Products for that category will load automatically
4. Enter **Quantity** for each product you want to order
5. The **Total** will calculate automatically (Quantity × Rate)
6. The **Grand Total** updates in real-time
7. Click **Save** to create the order
8. You'll be redirected to a success page

### Viewing Orders

Orders are saved in the database. To view them:

1. Go to Django admin
2. Navigate to **Orders** section
3. View all created orders with their items

## API Endpoints

### GET `/product/`

- Displays the order taking form
- Returns all categories and products initially

### POST `/product/`

- Creates a new order with selected items
- Validates category selection and item quantities
- Redirects to success page on completion

### GET `/get-products/?category_id=<id>`

- Returns JSON list of products for a specific category
- Used by AJAX for dynamic product loading
- Returns: `[{"id": 1, "name": "Cola", "rate": 1.50}, ...]`

### GET `/success/`

- Displays order success message
- Shows link to create new orders

## Features in Detail

### Dynamic Product Loading

- When you select a category, JavaScript makes an AJAX request to `/get-products/`
- The server filters products by category using the ManyToMany relationship
- Products are dynamically inserted into the table without page reload

### Real-time Calculations

- JavaScript listens to quantity input changes
- Calculates: `Total = Quantity × Rate` for each item
- Sums all totals to calculate Grand Total
- Updates automatically as you change quantities

### Form Validation

- Checks if category is selected before saving
- Ensures at least one product has quantity > 0
- Shows error messages on the form if validation fails

## Troubleshooting

### Issue: "404 Not Found" when selecting category

- **Solution**: Ensure URLs are properly configured in `ecommerce/urls.py`
- Check that order app URLs are included: `path('', include('order.urls'))`

### Issue: No products shown after selecting category

- **Solution**: Products must be linked to the category through Django admin
- Go to admin → ProductCategory → Edit category → Select products in `product_name` field

### Issue: Order not being saved

- **Solution**:
  - Ensure you selected a category
  - Ensure at least one product has quantity > 0
  - Check Django console for error messages

### Issue: Database errors

- **Solution**: Run migrations again
  ```powershell
  python manage.py migrate
  ```

## Future Enhancements

- Order history and order details view
- Customer information (name, email, phone)
- Payment integration
- Inventory management
- Order status tracking
- Email notifications
- Reporting and analytics
- User authentication for customers

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, check the Django documentation at https://docs.djangoproject.com/
