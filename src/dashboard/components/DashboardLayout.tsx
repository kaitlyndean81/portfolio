import { NavLink, Outlet } from 'react-router-dom'
import {
  LayoutDashboard,
  FileText,
  Trash2,
  FolderOpen,
  Tags,
  BarChart3,
  Bell,
  Settings,
  ExternalLink,
} from 'lucide-react'

const navigation = [
  {
    label: 'Overview',
    path: '/dashboard',
    icon: LayoutDashboard,
    end: true,
  },
  {
    label: 'Articles',
    path: '/dashboard/articles',
    icon: FileText,
  },
    {
    label: 'Trash',
    path: '/dashboard/trash',
    icon: Trash2,
  },
  {
    label: 'Categories',
    path: '/dashboard/categories',
    icon: FolderOpen,
  },
  {
    label: 'Tags',
    path: '/dashboard/tags',
    icon: Tags,
  },
  {
    label: 'Analytics',
    path: '/dashboard/analytics',
    icon: BarChart3,
  },
  {
    label: 'Notifications',
    path: '/dashboard/notifications',
    icon: Bell,
  },
  {
    label: 'Settings',
    path: '/dashboard/settings',
    icon: Settings,
  },
]

function DashboardLayout() {
  return (
    <div className="dashboard-layout">
      <aside className="dashboard-sidebar">
        <div className="dashboard-brand">
          <span className="dashboard-brand-name">Writing Studio</span>
          <span className="dashboard-brand-subtitle">
            Private workspace
          </span>
        </div>

        <nav className="dashboard-navigation" aria-label="Dashboard navigation">
          {navigation.map((item) => {
            const Icon = item.icon

            return (
              <NavLink
                key={item.path}
                to={item.path}
                end={item.end}
                className={({ isActive }) =>
                  isActive ? 'dashboard-nav-link active' : 'dashboard-nav-link'
                }
              >
                <Icon size={19} strokeWidth={1.8} />
                <span>{item.label}</span>
              </NavLink>
            )
          })}
        </nav>

        <div className="dashboard-sidebar-footer">
          <NavLink to="/" className="dashboard-return-link">
            <ExternalLink size={17} />
            <span>View portfolio</span>
          </NavLink>
        </div>
      </aside>

      <div className="dashboard-main">
        <header className="dashboard-topbar">
          <span>Personal Writing Workspace</span>
        </header>

        <main className="dashboard-content">
          <Outlet />
        </main>
      </div>
    </div>
  )
}

export default DashboardLayout